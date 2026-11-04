"""Agent base class and message primitives."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Message:
    role: str  # "user", "assistant", "system"
    content: str
    agent_name: Optional[str] = None


@dataclass
class Agent:
    name: str
    role: str
    system_prompt: str
    handoff_targets: list[str] = field(default_factory=list)

    def receive(self, message: Message) -> Message:
        """Process an incoming message and produce a response (stub)."""
        return Message(
            role="assistant",
            content=f"[{self.name} ({self.role})] handled: {message.content[:60]}",
            agent_name=self.name,
        )
