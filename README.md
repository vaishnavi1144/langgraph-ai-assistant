🧠 LangGraph AI Assistant (RAG + Multi-Agent System)
🚀 Overview

This project is a Generative AI multi-agent system built using LangGraph and LangChain. It implements a RAG (Retrieval Augmented Generation) pipeline with multiple intelligent agents that collaboratively process user queries, retrieve relevant context, refine prompts, and generate high-quality AI responses.

The system simulates a production-grade AI architecture similar to modern LLM-based applications used in enterprise AI systems.

⚙️ Features
🧩 Multi-Agent Workflow using LangGraph
📚 RAG Pipeline with FAISS vector database
🔍 Query rewriting for better retrieval accuracy
🧠 Context-based response generation using LLMs
🧾 Knowledge base ingestion from local documents
⚡ Fast inference pipeline using Groq API
🖥️ Streamlit-based interactive UI
🧪 Modular architecture for scalability

🏗️ System Architecture
User Query
    ↓
Query Rewriter Agent
    ↓
Retriever (FAISS Vector DB)
    ↓
Context Injection
    ↓
LLM Generator Agent
    ↓
Critic / Refinement Agent
    ↓
Final Answer Output

🛠️ Tech Stack
Python 🐍
LangChain 🧠
LangGraph 🔗
FAISS (Vector Database) 📦
Groq LLM API ⚡
Sentence Transformers 🤗
Streamlit 🎨
PyTorch 🔥

📂 Project Structure
langgraph-project/
│── app.py              # Entry point
│── graph.py            # LangGraph workflow
│── agents.py           # Multi-agent logic
│── retriever.py        # FAISS vector search
│── app_ui.py           # Streamlit UI
│── knowledge.txt       # Knowledge base
│── .env                # API keys (not uploaded)

🧠 How It Works
User enters a query
Query is rewritten for better retrieval
Relevant documents are fetched using FAISS
Context is passed to LLM
Response is generated
Critic agent refines output for accuracy
Final answer is displayed to user

📦 Installation & Setup
# Clone repo
git clone https://github.com/vaishnavi1144/langgraph-ai-assistant.git

# Move into directory
cd langgraph-ai-assistant

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

🔐 Environment Variables
Create a .env file:
GROQ_API_KEY=your_api_key_here

🎯 Key Learnings
Building multi-agent AI systems using LangGraph
Designing RAG pipelines with vector databases
LLM orchestration and prompt engineering
Production-style AI system architecture
API integration with Groq LLMs
Debugging real-world AI workflows

💡 Future Improvements
Add memory-based conversational context
Deploy using Docker + AWS/GCP
Add authentication layer
Improve evaluation metrics for responses
Add real-time streaming responses

👩‍💻 Author

Vaishnavi Vangala
B.Tech CSE (AI & ML)
GitHub: https://github.com/vaishnavi1144
LinkedIn: https://www.linkedin.com/in/vaishnavi-vangala-35bb9832a

⭐ Project Impact

This project demonstrates:

Real-world GenAI engineering skills
Multi-agent AI system design
Production-level RAG pipeline implementation
Strong foundation in LLM application architecture
