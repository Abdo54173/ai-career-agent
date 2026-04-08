from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# cache
_embedding_model = None
_vector_store = None


def get_embedding_model():
    global _embedding_model

    if _embedding_model is None:
        _embedding_model = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

    return _embedding_model


def load_and_process_pdf(pdf_path):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = text_splitter.split_documents(documents)

    return chunks


def create_vector_store(chunks):
    texts = [doc.page_content for doc in chunks]

    embedding_model = get_embedding_model()  # use cache

    vector_store = FAISS.from_texts(
        texts,
        embedding_model
    )

    return vector_store


def save_vector_store(vector_store, path="data/vector_db"):
    vector_store.save_local(path)


def load_vector_store(path="data/vector_db"):
    global _vector_store

    if _vector_store is None:
        embedding_model = get_embedding_model()

        _vector_store = FAISS.load_local(
            path,
            embeddings=embedding_model,
            allow_dangerous_deserialization=True
        )

    return _vector_store