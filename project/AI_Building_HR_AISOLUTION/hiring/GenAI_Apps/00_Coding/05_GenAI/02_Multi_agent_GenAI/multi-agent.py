import streamlit as st
import os
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.chat_models import ChatOllama
from langgraph.graph import StateGraph, START, END
from typing import Annotated, Literal, TypedDict
from langgraph.checkpoint.memory import MemorySaver
from langchain.tools import tool

# --- 1. Define the LLM and the tools for your agents ---
# Using a local LLM via Ollama for this example.
# Make sure Ollama is running and has the `llama3` model pulled.
# You can replace this with any LLM integrated with LangChain.
llm = ChatOllama(model="llama3")

# Define a tool for web search (placeholder for this example)
@tool
def search_tool(query: str) -> str:
    """Performs a web search based on the query."""
    # In a real app, you would integrate a search API here (e.g., Tavily, Serper)
    return f"Search results for: '{query}'..."

# --- 2. Define the graph state and the agents (nodes) ---
class ResearchState(TypedDict):
    """The state for our multi-agent graph."""
    query: str
    context: list[str]
    report: str
    next: Literal["researcher", "summarizer", "end"]

# Agent nodes
def researcher_node(state: ResearchState) -> ResearchState:
    """Agent that performs the research."""
    st.info("Researcher Agent: Performing search...", icon="🕵️")
    search_result = search_tool.invoke(state['query'])
    new_context = state['context'] + [search_result]
    
    # Decide if more searching is needed or if ready to summarize
    # This logic can be more complex, but for this example, we proceed.
    response = llm.invoke(f"Based on the query: {state['query']} and context: {new_context}, do we have enough information? If yes, answer 'summarize'. If no, answer 'research'.")
    next_step = "summarizer" if "summarize" in response.content.lower() else "researcher"
    
    return {"context": new_context, "next": next_step}

def summarizer_node(state: ResearchState) -> ResearchState:
    """Agent that summarizes the research findings."""
    st.info("Summarizer Agent: Creating the final report...", icon="✍️")
    final_prompt = f"Given the following information from the researcher: {state['context']}. Write a detailed summary about: {state['query']}."
    summary = llm.invoke(final_prompt)
    
    return {"report": summary.content, "next": "end"}

# --- 3. Define the routing logic (conditional edges) ---
def route_next_step(state: ResearchState) -> Literal["researcher", "summarizer", "end"]:
    """Routes the workflow based on the 'next' state."""
    return state['next']

# --- 4. Build the LangGraph workflow ---
builder = StateGraph(ResearchState)
builder.add_node("researcher", researcher_node)
builder.add_node("summarizer", summarizer_node)

builder.add_edge(START, "researcher")

# Add conditional routing
builder.add_conditional_edges(
    "researcher",
    route_next_step,
    {"researcher": "researcher", "summarizer": "summarizer"}
)

builder.add_edge("summarizer", END)
graph = builder.compile(checkpointer=MemorySaver())

# --- 5. Streamlit app interface ---
st.title("Multi-Agent Research Assistant")

if 'messages' not in st.session_state:
    st.session_state.messages = []
    st.session_state.thread_id = "default-thread" # Unique ID for each conversation

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_query = st.chat_input("Enter your research topic...")
if user_query:
    # Display user query
    with st.chat_message("user"):
        st.write(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    # Invoke the multi-agent graph
    initial_state = ResearchState(query=user_query, context=[], report="", next="researcher")
    config = {"configurable": {"thread_id": st.session_state.thread_id}}
    
    response = ""
    with st.chat_message("assistant"):
        with st.spinner("Assistant thinking..."):
            for step in graph.stream(initial_state, config):
                step_content = ""
                # Get the latest message from the stream
                if "__end__" in step:
                    final_state = step["__end__"]
                    if final_state["report"]:
                        step_content = final_state["report"]
                
                if step_content:
                    st.write(step_content)
                    response += step_content
            
            # Store the final response in session state
            st.session_state.messages.append({"role": "assistant", "content": response})

