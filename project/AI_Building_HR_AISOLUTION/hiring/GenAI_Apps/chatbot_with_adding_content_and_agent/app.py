import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema.runnable import RunnableWithMessageHistory
from langchain_community.chat_message_histories import StreamlitChatMessageHistory

st.set_page_config(page_title="LangChain Chatbot", page_icon="🦜")
st.title("🦜🔗 AI Chatbot with Memory")
st.info("This is a simple chatbot that remembers your conversation history.")

if "OPENAI_API_KEY" not in st.secrets:
    st.warning("Please add your OpenAI API key to `.streamlit/secrets.toml`.")
    st.stop()

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, openai_api_key=st.secrets["OPENAI_API_KEY"])
history = StreamlitChatMessageHistory(key="chat_messages")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an AI assistant. Answer the user's questions based on the conversation history."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ]
)

chain = prompt | llm
chain_with_history = RunnableWithMessageHistory(
    chain,
    lambda session_id: history,
    input_messages_key="question",
    history_messages_key="history",
)

for msg in history.messages:
    st.chat_message(msg.type).write(msg.content)

if prompt_input := st.chat_input("What is up?"):
    st.chat_message("human").write(prompt_input)
    
    with st.chat_message("assistant"):
        response_stream = chain_with_history.stream(
            {"question": prompt_input},
            config={"configurable": {"session_id": "any"}}
        )
        st.write_stream(response_stream)
