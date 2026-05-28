from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"
)

# -------- Rewrite Agent --------
def rewrite_query(state):
    prompt = ChatPromptTemplate.from_template(
        "Rewrite this question to be clearer and more detailed:\n\n{query}"
    )
    chain = prompt | llm
    res = chain.invoke({"query": state["query"]})
    return {"query": res.content}


# -------- Answer Agent --------
def generate_answer(state):
    prompt = ChatPromptTemplate.from_template(
        """
Answer the question using the given context.

Question:
{query}

Context:
{context}
"""
    )
    chain = prompt | llm
    res = chain.invoke({
        "query": state["query"],
        "context": state["context"]
    })
    return {"answer": res.content}


# -------- Critic Agent --------
def critic_agent(state):
    prompt = ChatPromptTemplate.from_template(
        """
You are a strict AI reviewer.

Check correctness, missing info, hallucinations.

Question:
{query}

Context:
{context}

Answer:
{answer}

Now return an improved final answer.
"""
    )
    chain = prompt | llm
    res = chain.invoke({
        "query": state["query"],
        "context": state["context"],
        "answer": state["answer"]
    })
    return {"final_answer": res.content}