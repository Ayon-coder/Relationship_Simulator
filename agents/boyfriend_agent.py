from config.config import llm
from prompts.boyfriend_prompt import BOYFRIEND_PROMPT

def build_boyfriend_chain():
    return BOYFRIEND_PROMPT | llm