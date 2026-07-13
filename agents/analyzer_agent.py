from config.config import llm
from prompts.analyzer_prompt import ANALYZER_PROMPT
from models.analyzer import SituationAnalysis

def build_analyzer_chain():
    return ANALYZER_PROMPT | llm.with_structured_output(SituationAnalysis)