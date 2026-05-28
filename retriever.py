from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings


def load_docs():
    with open("knowledge.txt", "r", encoding="utf-8") as f:
        return f.read()


def build_vector_db():
    text = load_docs()

    splitter = CharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    docs = splitter.create_documents([text])

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_documents(docs, embeddings)

    return db


def retrieve_context(query, db):
    docs = db.similarity_search(query, k=2)
    return "\n".join([d.page_content for d in docs])