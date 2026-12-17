"""Streamlit app for the HR assistant.

This app provides an interface to interact with the HR assistant.
run by executing `streamlit run app.py` in the terminal.
"""

import streamlit as st
from hr_assistant.pipeline import build_hr_assistant, ask_hr_assistant

st.set_page_config(page_title="HR Policy Assistant", page_icon="🤖", )
st.html("""
<style>
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        flex-direction: row-reverse;
        margin-left: auto;
        width: fit-content;
        max-width: 85%;
        text-align: right;
    }
</style>
""")
st.title("🤖 HR Policy Assistant")
st.caption("Ask questions about your company's HR policies and get instant answers.")

@st.cache_resource
def get_agent():
    return build_hr_assistant()

agent = get_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

#show past messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# get new question from user and display answer

question = st.chat_input("Ask a question about HR policies:")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
       with st.spinner("Thinking..."):
           answer = ask_hr_assistant(agent, question)
           st.markdown(answer)
           st.session_state.messages.append({"role": "assistant", "content": answer})
