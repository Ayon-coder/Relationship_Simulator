from dataclasses import dataclass, field
from langchain_core.messages import BaseMessage

@dataclass
class ConversationState:
    
    situation: str = ""
    starter: str = ""
    issue_owner: str = ""
    summary: str = ""
    messages: list[BaseMessage] = field(default_factory=list)
    round: int = 0
    status: str = "continue"
    verdict: str = ""