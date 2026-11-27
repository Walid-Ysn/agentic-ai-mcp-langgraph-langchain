"""Interface Streamlit minimale pour le graphe agentic RAG."""
import streamlit as st  # pyright: ignore[reportMissingImports]
from rag_app import rag_graph
st.set_page_config(page_title="Assistant Agentic RAG", page_icon=":robot_face:")
st.title("Assistant Agentic RAG")
question=st.chat_input("Décrivez votre question")
if question:
    st.chat_message("user").write(question)
    with st.spinner("Recherche dans le manuel…"):
        result=rag_graph.invoke({"question":question,"route":"direct","passages":[],"answer":""})
    st.chat_message("assistant").write(result["answer"])
    for passage in result.get("passages",[]):
        st.caption(f"{passage['source']} — page {passage['page']}")
