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

load_dotenv()

class LLMService:
    def __init__(self, system_prompt: str, model_name: str = None):
        """
        Start service of LLM with session memory.
        """
        model_name = OllamaLLM(model=os.getenv('MODEL_NAME'))
        self.model = model_name
        self.memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        self.prompt = ChatPromptTemplate(
            [
                SystemMessagePromptTemplate.from_template(system_prompt),
                MessagesPlaceholder(variable_name="chat_history"),
                HumanMessagePromptTemplate.from_template("{text}"),
            ]
        )
        self.chain = LLMChain(llm=self.model, prompt=self.prompt, memory=self.memory)

    def query(self, user_input: str) -> str:
        """
        Send message to LLM and return the response.
        """
        response = self.chain.invoke({"text": user_input})
        return response["text"]

    def reset_memory(self):
        """Delete memory of the actual session."""
        self.memory.clear()

    def get_context(self):
        """Return session memory."""
        return self.memory.chat_memory.messages