#TODO: Orchestator file to route pages, components etc
import streamlit as st
import random
import time
import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_URL = os.getenv('API_URL')
chat_api_url = f"{API_URL}chat"
save_api_url = f"{API_URL}projects/save_description"

def response_generator(prompt):
    response = requests.post(chat_api_url, json={"message": prompt})
    
    if response.status_code == 200:
        data = response.json()
        for word in data["response"]:
            yield word
            time.sleep(0.02)
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")

st.title("Plan My AIdea")
st.caption("Collaborative assistant to devise and structure your projects")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_llm_response" not in st.session_state:
    st.session_state.last_llm_response = ""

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
        st.session_state.last_llm_response = response
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

if st.session_state.last_llm_response:
    llm_text = st.session_state.last_llm_response.lower()
    # Simple detection: if you have the key sections
    is_ready = all(keyword in llm_text for keyword in [
        "título", "descripción", "objetivos", "características" # change to english when back is done :)
    ])

    if is_ready:
        st.success("✅ It looks like the project description is complete.")
        if st.button("💾 Save Project Description"):
            with st.spinner("Saving Description..."):
                response = requests.post(save_api_url, json={
                    "llm_response": st.session_state.last_llm_response
                })
                if response.status_code == 200:
                    project = response.json()
                    st.success("Project saved successfully 🎉")
                    st.json(project)
                else:
                    st.error(f"Failed to save the project: {response.text}")
    else:
        st.info("A complete description of the project is not yet detected.")
