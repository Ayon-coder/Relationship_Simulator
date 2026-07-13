from config.config import llm
from prompts.girlfriend_prompt import GIRLFRIEND_PROMPT

def build_girlfriend_chain():
    return GIRLFRIEND_PROMPT | llm