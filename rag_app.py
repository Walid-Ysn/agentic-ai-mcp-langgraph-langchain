import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph

load_dotenv()

MANUEL = [
    {
        "texte": "PX-200 : voyant papier clignotant = bourrage papier. "
        "Retirer le papier par le capot arrière.",
        "source": "manuel_PX200.pdf",
        "page": 12,
    },
    {
        "texte": "PX-200 : voyant encre clignotant = vérifier la cartouche.",
        "source": "manuel_PX200.pdf",
        "page": 19,
    },
]


class RAGState(TypedDict):
    question: str
    route: Literal["retrieve", "direct"]
    passages: list[dict[str, str | int]]
    answer: str


def classifier(state: RAGState) -> dict[str, str]:
    question = state["question"].lower()
    should_retrieve = any(
        term in question for term in ("px-200", "voyant", "manuel", "pictogramme")
    )
    return {"route": "retrieve" if should_retrieve else "direct"}


def choose_route(state: RAGState) -> Literal["retrieve", "direct"]:
    return state["route"]


def retrieve(state: RAGState) -> dict[str, list[dict[str, str | int]]]:
    terms = [term for term in state["question"].lower().split() if len(term) > 3]
    ranked_passages = sorted(
        MANUEL,
        key=lambda passage: sum(
            term in passage["texte"].lower() for term in terms
        ),
        reverse=True,
    )
    return {"passages": ranked_passages[:2]}


def generate(state: RAGState) -> dict[str, str]:
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "GROQ_API_KEY est absente. Ajoutez-la dans le fichier .env avant "
            "de poser une question sur le manuel."
        )

    context = "\n".join(
        f"[{passage['source']} p.{passage['page']}] {passage['texte']}"
        for passage in state.get("passages", [])
    )
    model = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=0,
    )
    response = model.invoke(
        [
            SystemMessage(
                content=(
                    "Réponds en français. Si des sources sont données, fonde-toi "
                    "dessus et cite-les. N'invente pas."
                )
            ),
            HumanMessage(
                content=(
                    f"Question: {state['question']}\n"
                    f"Sources:\n{context or '(aucune)'}"
                )
            ),
        ]
    )
    return {"answer": response.content}


def direct(state: RAGState) -> dict[str, str | list[dict[str, str | int]]]:
    return {
        "passages": [],
        "answer": (
            "Je ne trouve pas cette question dans le périmètre du manuel PX-200. "
            "Précisez le modèle ou le symptôme."
        ),
    }


workflow = StateGraph(RAGState)
workflow.add_node("classify", classifier)
workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)
workflow.add_node("direct", direct)
workflow.add_edge(START, "classify")
workflow.add_conditional_edges(
    "classify",
    choose_route,
    {"retrieve": "retrieve", "direct": "direct"},
)
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)
workflow.add_edge("direct", END)

rag_graph = workflow.compile()
