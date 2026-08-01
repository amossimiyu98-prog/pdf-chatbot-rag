import os

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def load_pdf(pdf_path):
    loader = PyPDFLoader(pdf_path)
    return loader.load()

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.split_documents(documents)

def create_vectorstore(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vectorstore

def save_vectorstore(vectorstore):
    vectorstore.save_local("vectorstore")
def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

def get_retriever():

    vectorstore = load_vectorstore()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever

def get_llm():

    llm = ChatOllama(
        model="llama3.2",
        base_url="http://127.0.0.1:11434",
        temperature=0
    )

    return llm

def format_docs(docs):

    return "\n\n".join(
        doc.page_content for doc in docs
    )

prompt = ChatPromptTemplate.from_template(
    """
You are an intelligent assistant for answering questions from uploaded PDF documents.

Use ONLY the information contained in the context below.

If the answer is not found in the document, reply:

"I couldn't find that information in the uploaded PDF."

Context:
{context}

Question:
{question}

Answer:
"""
)
def get_rag_chain():

    retriever = get_retriever()

    llm = get_llm()

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain

def ask_question(question):

    chain = get_rag_chain()

    answer = chain.invoke(question)

    docs = get_retriever().invoke(question)

    return {
        "answer": answer,
        "sources": docs
    }