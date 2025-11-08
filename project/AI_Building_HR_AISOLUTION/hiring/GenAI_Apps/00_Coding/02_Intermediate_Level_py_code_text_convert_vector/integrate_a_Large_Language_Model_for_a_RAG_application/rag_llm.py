import streamlit as st
import chromadb
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.text_splitter import CharacterTextSplitter
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# --- Initialize ---
# In-memory ChromaDB client
client = chromadb.Client()

# OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings()

# OpenAI Chat Model
llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")

# Sample documents for our knowledge base
raw_documents = [
    "The Amazon rainforest is the world's largest tropical rainforest.",
    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is the process used by plants to convert light energy into chemical energy.",
    "The River Nile is one of the longest rivers in the world.",
    "The Mona Lisa is a famous portrait painting by Leonardo da Vinci."
]

# --- Ingestion Pipeline ---
def ingest_documents_to_chroma(documents, client, embeddings_model):
    """Chunks documents and stores them in ChromaDB."""
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=0)
    docs = text_splitter.create_documents(documents)
    
    # Create a new ChromaDB vector store from the documents
    vectorstore = Chroma.from_documents(
        docs, 
        embedding=embeddings_model, 
        client=client, 
        collection_name="rag_documents"
    )
    return vectorstore

# Ingest our documents
vectorstore = ingest_documents_to_chroma(raw_documents, client, embeddings_model)

# --- RAG Chain Setup ---
# Create a retriever from the vector store
retriever = vectorstore.as_retriever()

# Create the RetrievalQA chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True
)

# --- Streamlit Interface ---
st.title("RAG Application with ChromaDB and LLM")
st.write("Ask a question based on the sample documents.")

# User input for the query
query_text = st.text_input("Enter your question:")

if query_text:
    with st.spinner("Generating response..."):
        # Run the RAG chain
        result = qa_chain.invoke({"query": query_text})
        
        st.subheader("Response:")
        st.info(result['result'])
        
        st.subheader("Source Document:")
        source_doc = result['source_documents'][0]
        st.write(f"**Content:** {source_doc.page_content}")

