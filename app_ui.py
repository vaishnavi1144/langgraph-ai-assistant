import streamlit as st

from graph import app

st.set_page_config(page_title="LangGraph AI Assistant")

st.title("🧠 LangGraph RAG AI Assistant")

st.write("Ask anything and the agent system will answer using RAG + Critic evaluation")

# Text input box
query = st.text_input("Enter your question:")

if st.button("Get Answer"):

    if query.strip() == "":
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking... 🤖"):

            result = app.invoke({"query": query})

            st.subheader("Final Answer")
            st.write(result["final_answer"])