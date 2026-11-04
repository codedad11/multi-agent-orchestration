from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .agent import Agent, Message


@dataclass
class Handoff:
    from_agent: str
    to_agent: str
    reason: str


@dataclass
class OrchestratorResult:
    final_message: Message
    turns: list[Message]
    handoffs: list[Handoff]


class Orchestrator:
    def __init__(self, agents: dict[str, Agent], start_agent: str):
        self.agents = agents
        self.start_agent = start_agent
        self.blackboard: list[Message] = []
        self.handoffs: list[Handoff] = []

    def run(self, initial_message: Message, max_turns: int = 10) -> OrchestratorResult:
        current = self.start_agent
        turns: list[Message] = []
        msg = initial_message

        for _ in range(max_turns):
            agent = self.agents[current]
            response = agent.receive(msg)
            response.agent_name = agent.name
            self.blackboard.append(response)
            turns.append(response)

            agent_names = list(self.agents.keys())
            current_index = agent_names.index(current)
            next_index = (current_index + 1) % len(agent_names)
            next_agent = agent_names[next_index]

            if next_agent == current:
                break

            self.handoffs.append(
                Handoff(from_agent=current, to_agent=next_agent, reason="turn rotation")
            )
            current = next_agent
            msg = Message(role="user", content=response.content)

        return OrchestratorResult(
            final_message=turns[-1] if turns else initial_message,
            turns=turns,
            handoffs=self.handoffs,
        )
