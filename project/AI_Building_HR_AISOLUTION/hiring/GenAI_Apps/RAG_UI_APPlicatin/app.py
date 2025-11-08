import streamlit as st
import argparse
import sys
import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
#Python -m streamlit run app.py -- --docs-dir C:\Users\hapalakila\Downloads\AI_Building\hiring\GenAI_Apps\RAG_UI_APPlicatin --chunk-size 10

def parse_args():
    """Parses command-line arguments and handles Streamlit conflicts."""
    parser = argparse.ArgumentParser(
        description="Streamlit RAG Application"
    )
    parser.add_argument(
        "--docs-dir",
        type=str,
        default="./docs",
        help="Directory containing PDF documents to process."
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=500,
        help="The chunk size for splitting documents."
    )
    # This try-except block is crucial for argparse to work with Streamlit's CLI.
    try:
        # Pass the remaining arguments to parse_args after removing the script name.
        args = parser.parse_args(sys.argv[1:])
    except SystemExit as e:
        # This exception is raised by argparse when --help or invalid args are used.
        # Streamlit keeps the app running, so we must exit hard.
        st.error(f"Error parsing command-line arguments: {e}")
        os._exit(e.code)
    return args

def initialize_rag(docs_dir, chunk_size):
    """Initializes the RAG chain and stores it in session state."""
    st.info(f"Loading documents from {docs_dir} with chunk size {chunk_size}...")
    
    docs_path = Path(docs_dir)
    if not docs_path.is_dir() or not any(docs_path.glob("*.pdf")):
        st.error(f"No PDF documents found in the specified directory: {docs_dir}")
        return None

    # Load and split documents
    all_splits = []
    for pdf_file in docs_path.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        splits = loader.load_and_split(text_splitter=CharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=0))
        all_splits.extend(splits)

    # Create vector store
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(documents=all_splits, embedding=embeddings)
    
    # Create RAG chain
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever()
    )
    
    st.success("RAG chain initialized successfully!")
    return rag_chain

# --- UI Layout ---
st.set_page_config(page_title="RAG Chatbot", page_icon="📚")
st.title("📚 HR-AISOLUTION - RAG Chat with Arguments")
st.caption("***A HR-AISOLUTION - RAG Chatbot*** using a RAG pipeline configured via command-line arguments.")

def main():
    """Main Streamlit application logic."""
    # 1. Parse arguments only once at the beginning of the script.
    #    Store them in session state to prevent re-parsing on each rerun.
    if "args" not in st.session_state:
        st.session_state.args = parse_args()

    args = st.session_state.args

    # Display configured arguments in the sidebar
    with st.sidebar:
        st.header("Configuration")
        st.write(f"**Document Directory:** `{args.docs_dir}`")
        st.write(f"**Chunk Size:** `{args.chunk_size}`")
        st.divider()
        st.write("To change these, restart the app with new arguments:")
        st.code("streamlit run app.py -- --docs-dir <path> --chunk-size <int>")

    # 2. Initialize RAG chain if not already in session state.
    if "rag_chain" not in st.session_state:
        st.session_state.rag_chain = initialize_rag(args.docs_dir, args.chunk_size)
    
    rag_chain = st.session_state.rag_chain

    if rag_chain is None:
        st.error("RAG system failed to initialize. Check the console for details.")
        return

    # 3. Chat Interface
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about the documents"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = rag_chain.invoke({"query": prompt})
                st.write(response['result'])
                st.session_state.messages.append({"role": "assistant", "content": response['result']})

if __name__ == '__main__':
    main()
