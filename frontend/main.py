import streamlit as st
import pandas as pd
import numpy as np


st.title('Echo bot')

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display all chat messages from history, on app rerur
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])


prompt = st.chat_input("What's up?")
if prompt is not None:
    # display user's message
    with st.chat_message("user"):
        st.markdown(prompt)

    # add user message to messages history
    st.session_state.messages.append({
        "role": "user",
        "text": prompt
    })


    response = f"Echo: {prompt}"
    # display robot's response
    with st.chat_message("assistant"):
        st.markdown(response)

    # add robot's response to messages history
    st.session_state.messages.append({
        "role": "assistant",
        "text": response
    })