#Memory for single sesion and persistance only when the backend is running
#TODO: Change memory managment, test LangGraph stuff of others types of memory
#TODO: Persistance on db

import os
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder
)
from prompt_factory import ideation_prompt

load_dotenv()
system_message_prompt = ideation_prompt.system_prompt
prompt = ChatPromptTemplate(
    [
        SystemMessagePromptTemplate.from_template(system_message_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        HumanMessagePromptTemplate.from_template("{text}"),
    ]
)

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

chat_chain = LLMChain(
    llm=OllamaLLM(model=os.getenv('MODEL_NAME')),
    prompt=prompt,
    memory=memory,
)

def query_llm(user_prompt: str) -> str:
    """
    Send prompt to local LLM with Ollama and return response
    """
    response = chat_chain.invoke({"text": user_prompt})
    return response["text"]
