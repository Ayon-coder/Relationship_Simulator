from pydantic import BaseModel
from typing import Literal

class JudgeDecision(BaseModel):
    status: Literal["continue", "resolved"]
    reason: str
    summary: str
    advice_for_boyfriend: str
    advice_for_girlfriend: str