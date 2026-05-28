from langgraph.graph import StateGraph
from typing import TypedDict

from agents import rewrite_query, generate_answer, critic_agent
from retriever import build_vector_db, retrieve_context


# -------- STATE --------
class State(TypedDict):
    query: str
    context: str
    answer: str
    final_answer: str


db = build_vector_db()


# -------- NODES --------
def rewrite_node(state):
    return rewrite_query(state)


def retrieve_node(state):
    context = retrieve_context(state["query"], db)
    return {"context": context}


def generate_node(state):
    return generate_answer(state)


def critic_node(state):
    return critic_agent(state)


# -------- GRAPH --------
graph = StateGraph(State)

graph.add_node("rewrite", rewrite_node)
graph.add_node("retrieve", retrieve_node)
graph.add_node("generate", generate_node)
graph.add_node("critic", critic_node)

graph.set_entry_point("rewrite")

graph.add_edge("rewrite", "retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", "critic")

graph.set_finish_point("critic")

app = graph.compile()


# -------- RUN --------
if __name__ == "__main__":
    result = app.invoke({"query": "What is generative AI?"})
    print("\nFINAL ANSWER:\n")
    print(result["final_answer"])