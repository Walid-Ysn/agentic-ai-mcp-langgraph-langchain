# Activité pratique — Agents IA, LangChain, LangGraph et MCP

## Contenu
- `A.ipynb` — LangChain : agent simple, mémoire par `thread_id`, tools, DuckDuckGo, Tavily, PythonREPLTool, dynamic_model, dynamic_prompt, gestion des erreurs, garde-fous, Human-in-the-Loop et RAG textuel.
- `B.ipynb` — LangGraph : état, nœuds, transitions conditionnelles, reducers/checkpointing, Agentic RAG, configuration indicative Studio et interface Streamlit.
- `C.ipynb` — MCP : serveur à deux outils, MCP Inspector, client LangChain en Streamable HTTP, procédure n8n et notes sur les deux dépôts de référence.
- `D.ipynb` — Synthèse SAV : orchestrateur exclusif, agents documentation/garantie, outil MCP multimodal (simulé localement), registre fictif en lecture seule et scénarios de test.
- `mcp_server.py` — serveur MCP autonome avec `rechercher_produit` et `calculer_garantie`.
- `rag_app.py` — graphe LangGraph RAG PX-200 exporté sous le nom `rag_graph`.
- `app_streamlit.py` — interface Streamlit connectée au graphe RAG.
- `requirements.txt` — dépendances Python indicatives.

## Installation
Utilisez Python 3.11+ dans un environnement virtuel puis installez les dépendances :

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
```

Ouvrez les notebooks avec JupyterLab ou VS Code et exécutez les cellules dans l’ordre. Les modèles de chat utilisent Groq : créez un fichier `.env` local, non versionné, avec `GROQ_API_KEY=...` (et, si besoin, `GROQ_MODEL=openai/gpt-oss-20b`). Vérifiez dans votre compte Groq que le modèle indiqué est disponible; vous pouvez ajuster `GROQ_MODEL`. Tavily nécessite aussi `TAVILY_API_KEY=...`. Les embeddings du notebook A utilisent Hugging Face en local et ne dépendent pas de l’API Groq; le premier lancement peut télécharger le modèle. Ne placez jamais une clé directement dans les notebooks. Les appels aux modèles et outils externes peuvent occasionner des coûts.

## Serveur MCP, Inspector et n8n
Lancez `python mcp_server.py`. Le serveur utilise Streamable HTTP, normalement à `http://localhost:8000/mcp`. Dans un second terminal, lancez `npx -y @modelcontextprotocol/inspector`, choisissez Streamable HTTP, saisissez cette URL, inspectez les outils et testez `rechercher_produit` puis `calculer_garantie`. `python-dateutil` est requis.

Pour n8n, configurez un nœud MCP Client Tool compatible Streamable HTTP, avec une URL accessible depuis n8n, puis reliez-le à un AI Agent avec modèle et à un déclencheur de chat. En Docker, `localhost` désigne le conteneur lui-même : utilisez un nom réseau ou une adresse joignable. Ajoutez TLS, authentification et restrictions réseau avant toute exposition partagée. La configuration n8n est décrite dans le notebook; elle doit être créée et testée dans l’instance de l’étudiant.

## LangGraph Studio et Streamlit
Le notebook B présente `langgraph.json` et le lancement local par `langgraph dev`. Le graphe démonstratif du notebook est également disponible dans `rag_app.py` sous le nom `rag_graph`. Après l'installation des dépendances et la configuration de `GROQ_API_KEY` dans `.env`, lancez l'interface :

```bash
python -m streamlit run app_streamlit.py
```

La base documentaire du graphe est un petit jeu de données simulé; les étapes Studio peuvent varier selon les versions installées.

## Scénarios de synthèse
1. Documentation : « Mon imprimante PX-200 affiche un voyant clignotant. Que signifie le pictogramme sur la photo jointe ? », image référencée `img_px200_01`. Routage attendu : `documentation` → `agent_documentaire`. Le notebook montre le mode démo; un vrai diagnostic nécessite un outil MCP distant `rag_multimodal` retournant passages, sources et figures.
2. Garantie : numéro `PX200-0042`. Routage attendu : `garantie` → `agent_garantie`. Le registre est fictif et l’outil est en lecture seule.

## Limites
Les notebooks sont des implémentations pédagogiques; aucun service distant, compte n8n, Studio ou Inspector n’est présenté comme ayant été démarré ou testé. Les API LangChain/LangGraph évoluent; adaptez les versions et vérifiez les middlewares installés. Le corpus RAG est miniature, le routeur de synthèse est déterministe et le registre de garantie est fictif. Une mise en production exige classification structurée, traitement des demandes ambiguës, sécurité des données et tests d’intégration.

## Ressources vidéo de l’énoncé
- LangChain Agentic AI : https://www.youtube.com/watch?v=Py_pgBfIbu0
- RAG : https://www.youtube.com/watch?v=knU0fSNOo9M
- LangGraph bases : https://www.youtube.com/watch?v=RVUyZ9yVthk
- LangGraph Agentic RAG : https://www.youtube.com/watch?v=LTVHV8JLY8E
- Démo MCP : https://www.youtube.com/watch?v=Uv68wa74uv0
- Synthèse : https://www.youtube.com/watch?v=VUbNj19QZE0
