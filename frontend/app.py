#TODO: Orchestator file to route pages, components etc
import streamlit as st
import random
import time
import requests
from dotenv import load_dotenv
import os

load_dotenv()


api_url = os.getenv('API_URL')

def response_generator(prompt):
    response = requests.post(api_url, json={"message": prompt})
    
    if response.status_code == 200:
        data = response.json()
        for word in data["response"]:
            yield word
            time.sleep(0.02)
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")

st.title("Plan My AIdea")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = st.write_stream(response_generator(prompt))
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
