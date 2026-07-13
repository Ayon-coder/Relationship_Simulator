import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
load_dotenv()

llm = ChatGroq(
    model = "llama-3.1-8b-instant",
    temperature=.2
)