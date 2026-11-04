"""Multi-Agent Orchestration.

Offline-first scaffold: specialized agents with handoffs, a shared blackboard,
and turn-taking. Pluggable LLM provider; mock included for testing.
"""

from .agent import Agent, Message
from .orchestrator import Orchestrator, Handoff

__all__ = ["Agent", "Message", "Orchestrator", "Handoff"]
__version__ = "0.1.0"
