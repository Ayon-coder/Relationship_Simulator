from config.config import llm
from prompts.judge_prompt import JUDGE_PROMPT
from models.judge import JudgeDecision

def build_judge_chain():
    return JUDGE_PROMPT | llm.with_structured_output(JudgeDecision)