from pydantic import BaseModel
from typing import Literal


class SituationAnalysis(BaseModel):
    starter: Literal["boyfriend", "girlfriend"]
    issue_owner: Literal["boyfriend", "girlfriend", "both", "unknown"]
    summary: str