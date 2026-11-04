from __future__ import annotations

from multi_agent_orch import Agent, Message, Orchestrator


def test_orchestrator_runs_turns_and_handoffs():
    agents = {
        "researcher": Agent(name="researcher", role="researcher", system_prompt="Find facts", handoff_targets=["writer"]),
        "writer": Agent(name="writer", role="writer", system_prompt="Draft answers", handoff_targets=["researcher"]),
    }
    orch = Orchestrator(agents, start_agent="researcher")
    result = orch.run(Message(role="user", content="Research quantum computing"), max_turns=4)

    assert len(result.turns) == 4
    assert len(result.handoffs) == 4
    assert result.final_message.agent_name in ("researcher", "writer")
    assert len(result.final_message.content) > 0


def test_blackboard_accumulates_messages():
    agents = {
        "a": Agent(name="a", role="role-a", system_prompt="x"),
        "b": Agent(name="b", role="role-b", system_prompt="y"),
    }
    orch = Orchestrator(agents, start_agent="a")
    orch.run(Message(role="user", content="hello"), max_turns=2)
    assert len(orch.blackboard) == 2
