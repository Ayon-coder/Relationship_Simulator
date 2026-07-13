from agents.boyfriend_agent import build_boyfriend_chain
from agents.girlfriend_agent import build_girlfriend_chain
from agents.judge_agent import build_judge_chain
from agents.analyzer_agent import build_analyzer_chain
from utils import print_analyzer_result, print_speaker, print_final_report
from pathlib import Path
from langchain_core.messages import AIMessage, HumanMessage

from state import ConversationState


def messages_for_agent(messages: list, agent_name: str) -> list:
    """Return messages with the agent's own turns as AIMessage and the other's as HumanMessage."""
    result = []
    for msg in messages:
        if isinstance(msg, AIMessage) and msg.name == agent_name:
            result.append(AIMessage(content=msg.content))
        else:
            result.append(HumanMessage(content=msg.content))
    return result


boyfriend_chain = build_boyfriend_chain()
girlfriend_chain = build_girlfriend_chain()
judge_chain = build_judge_chain()
analyzer_chain = build_analyzer_chain()

BACKGROUND = Path("prompts/relationship_stat.md").read_text(encoding="utf-8")

def initialize_conversation(situation: str) -> ConversationState:


    analysis = analyzer_chain.invoke(
        {
            "situation" : situation
        }
    )
    state = ConversationState(
        situation=situation,
        starter=analysis.starter,
        issue_owner=analysis.issue_owner,
        summary=analysis.summary,
    )

    return state

def boyfriend_turn(state: ConversationState) -> ConversationState:

    boyfriend_response = boyfriend_chain.invoke(
        {
            "situation": state.situation,
            "messages": messages_for_agent(state.messages, "boyfriend")
        }
    )

    print_speaker(
        "BOYFRIEND",
        boyfriend_response.content
    )

    state.messages.append(
        AIMessage(
            content=boyfriend_response.content,
            name="boyfriend"
        )
    )

    return state

def girlfriend_turn(state: ConversationState) -> ConversationState:

    girlfriend_response = girlfriend_chain.invoke(
        {
            "situation": state.situation,
            "messages": messages_for_agent(state.messages, "girlfriend")
        }
    )

    print_speaker(
        "GIRLFRIEND",
        girlfriend_response.content
    )

    state.messages.append(
    AIMessage(
        content=girlfriend_response.content,
        name="girlfriend"
    )
)

    return state


def judge_turn(state: ConversationState) -> ConversationState:

    judge_result = judge_chain.invoke(
        {
            "BACKGROUND": BACKGROUND,
            "messages": state.messages,
            "situation": state.situation
            
        }
    )

    state.status = judge_result.status
    state.verdict = judge_result.summary
    state.judge_reason = judge_result.reason
    state.boyfriend_advice = judge_result.advice_for_boyfriend
    state.girlfriend_advice = judge_result.advice_for_girlfriend

    print_speaker(
        "Judge",
        f"{state.status.upper()}\n\n{state.verdict}"
    )

    return state

def start_conversation(situation: str) -> ConversationState:
    
    state = initialize_conversation(situation)
    print_analyzer_result(state)

    MAX_ROUNDS = 5

    while state.status == "continue" and state.round < MAX_ROUNDS:

        if state.starter == "boyfriend":

            state = boyfriend_turn(state)
            state = girlfriend_turn(state)

        else:

            state = girlfriend_turn(state)
            state = boyfriend_turn(state)

        state = judge_turn(state)
        state.round += 1

    print_final_report(state)

    return state
            