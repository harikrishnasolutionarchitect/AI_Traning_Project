import os
import chromadb
import gradio as gr
from dotenv import load_dotenv
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.text_splitter import CharacterTextSplitter

# Load environment variables
load_dotenv()

# --- Initialize RAG components (same as before) ---
client = chromadb.Client()
embeddings_model = OpenAIEmbeddings()
llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")

raw_documents = [
    "The Amazon rainforest is the world's largest tropical rainforest.",
    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is the process used by plants to convert light energy into chemical energy.",
    "The River Nile is one of the longest rivers in the world.",
    "The Mona Lisa is a famous portrait painting by Leonardo da Vinci."
]

def ingest_documents_to_chroma(documents, client, embeddings_model):
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=0)
    docs = text_splitter.create_documents(documents)
    vectorstore = Chroma.from_documents(docs, embedding=embeddings_model, client=client, collection_name="rag_documents")
    return vectorstore

vectorstore = ingest_documents_to_chroma(raw_documents, client, embeddings_model)
retriever = vectorstore.as_retriever()
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
rag_chain = ConversationalRetrievalChain.from_llm(llm=llm, retriever=retriever, memory=memory)

# --- Gradio Interface ---
def predict(message, history):
    """Handles the chatbot logic for Gradio."""
    # Gradio's history is [user_msg, bot_msg, user_msg, bot_msg, ...]
    # LangChain's memory automatically manages the chat history
    response = rag_chain.invoke({"question": message})
    return response['answer']

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# RAG Chatbot with Gradio")
    gr.Markdown("Ask a question about the sample documents below.")
    with gr.Accordion("Sample Documents", open=False):
        gr.Markdown("- The Amazon rainforest is the world's largest tropical rainforest.\n- The Eiffel Tower is located in Paris, France.\n- Photosynthesis is the process used by plants to convert light energy into chemical energy.\n- The River Nile is one of the longest rivers in the world.\n- The Mona Lisa is a famous portrait painting by Leonardo da Vinci.")
    
    gr.ChatInterface(
        fn=predict,
        chatbot=gr.Chatbot(height=500),
        textbox=gr.Textbox(placeholder="Ask a question about the documents...", container=False, scale=7),
        title="RAG Chatbot",
        description="Ask me anything about the provided documents.",
        theme="soft",
        examples=[
            "What is the largest tropical rainforest?",
            "Who painted the Mona Lisa?",
            "Explain the process of photosynthesis.",
            "Where is the Eiffel Tower located?"
        ],
        cache_examples=True,
    )

if __name__ == "__main__":
    demo.launch()
