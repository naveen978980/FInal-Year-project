import pytest

import app.orchestration.engine as engine_module

from app.orchestration.engine import SimulatedCrash


# Fake agents avoid loading the actual LLM during testing.
class FakeAgent:

    def __init__(self, name):
        self.name = name

    def execute(self, input_data):
        return f"{self.name} output"


# Fake agent manager.
class FakeAgentManager:

    def __init__(self):
        self.execution_order = [
            "Research Agent",
            "Analysis Agent",
            "Report Agent"
        ]

        self.agents = {
            name: FakeAgent(name)
            for name in self.execution_order
        }

    def get_execution_order(self):
        return self.execution_order

    def get_agent(self, agent_name):
        return self.agents.get(agent_name)


def test_execution_trace_after_recovery(monkeypatch, tmp_path):

    # Use a temporary directory for checkpoint files.
    monkeypatch.chdir(tmp_path)

    # Replace real agents with fake agents.
    monkeypatch.setattr(
        engine_module,
        "AgentManager",
        FakeAgentManager
    )

    engine = engine_module.WorkflowEngine()

    # Simulate a crash after the Research Agent.
    with pytest.raises(SimulatedCrash) as crash:

        engine.execute_workflow(
            user_prompt="Test workflow execution trace",
            simulate_crash_after="Research Agent"
        )

    # Recover and complete the workflow.
    state = engine.resume_workflow(
        crash.value.checkpoint_id,
        crash.value.run_id
    )

    events = state.execution_events

    # Extract event types.
    event_types = [
        event.event_type
        for event in events
    ]

    # Verify workflow lifecycle events.
    assert "workflow_started" in event_types
    assert "workflow_resumed" in event_types
    assert "workflow_completed" in event_types

    # Verify all agents started and completed.
    for agent_name in [
        "Research Agent",
        "Analysis Agent",
        "Report Agent"
    ]:

        agent_started = any(
            event.event_type == "agent_started"
            and event.agent == agent_name
            for event in events
        )

        agent_completed = any(
            event.event_type == "agent_completed"
            and event.agent == agent_name
            for event in events
        )

        assert agent_started
        assert agent_completed

    # Verify checkpoint events exist.
    assert "checkpoint_saved" in event_types

    # Verify event metadata.
    for event in events:

        assert event.run_id == state.run_id
        assert event.timestamp is not None

    # Verify final workflow status.
    assert state.execution_status == "completed"

    print("\nExecution trace validation passed!")