# multi-agent-orchestration

Multi-agent orchestration: specialized agents with handoffs, a shared blackboard, and turn-taking.

> Pilot project — offline-first mock agents. Real LLM providers can be wired in later.

## Concepts

- **Agent**: has a name, role, system prompt, and optional handoff targets.
- **Message**: role + content, passed between agents.
- **Orchestrator**: runs turn-taking, records handoffs, and maintains a blackboard.
- **Handoff**: a transfer of control from one agent to another with a reason.

## Install

```bash
pip install -e .
```

## Quick start

```python
from multi_agent_orch import Agent, Message, Orchestrator

agents = {
    "researcher": Agent(name="researcher", role="researcher", system_prompt="Find facts"),
    "writer": Agent(name="writer", role="writer", system_prompt="Draft answers"),
}
orch = Orchestrator(agents, start_agent="researcher")
result = orch.run(Message(role="user", content="Research quantum computing"), max_turns=4)
print(result.final_message.content)
```

## Run tests

```bash
pip install pytest
pytest
```

## Roadmap

- Real LLM provider per agent
- Conditional handoffs based on agent output
- Tool use within agents
- Human-in-the-loop approval gates
- Graph-based workflow (not just round-robin)
