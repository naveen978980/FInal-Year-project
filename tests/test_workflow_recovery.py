import pytest

import app.orchestration.engine as engine_module

from app.orchestration.engine import SimulatedCrash
from app.schemas.constraints import Constraint, ConstraintContract


# Fake agents prevent the test from loading the actual LLM.
class FakeAgent:

    def __init__(self, name):
        self.name = name

    def execute(self, input_data):
        return f"{self.name} processed: {input_data}"


# Fake agent manager uses the same execution order.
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


def test_complete_workflow_crash_and_recovery(monkeypatch, tmp_path):

    # Keep checkpoint files inside pytest's temporary directory.
    monkeypatch.chdir(tmp_path)

    # Replace real agents with lightweight fake agents.
    monkeypatch.setattr(
        engine_module,
        "AgentManager",
        FakeAgentManager
    )

    # Create workflow engine.
    engine = engine_module.WorkflowEngine()

    # Define the original user constraints.
    contract = ConstraintContract(
        original_prompt="Find five smartphones under ₹30,000.",
        constraints=[
            Constraint(
                id="C1",
                description="Find five smartphones",
                type="quantity",
                value=5
            ),
            Constraint(
                id="C2",
                description="Budget below ₹30,000",
                type="budget",
                value=30000
            )
        ]
    )

    # Start workflow and simulate a crash after Research Agent.
    with pytest.raises(SimulatedCrash) as crash:

        engine.execute_workflow(
            user_prompt=contract.original_prompt,
            constraints=contract,
            simulate_crash_after="Research Agent"
        )

    # Obtain checkpoint details from the simulated crash.
    checkpoint_id = crash.value.checkpoint_id
    run_id = crash.value.run_id

    # Resume the workflow from the saved checkpoint.
    recovered_state = engine.resume_workflow(
        checkpoint_id,
        run_id
    )

    # Verify that all three agents completed.
    assert recovered_state.completed_agents == [
        "Research Agent",
        "Analysis Agent",
        "Report Agent"
    ]

    # Verify that the workflow completed successfully.
    assert recovered_state.execution_status == "completed"

    # Verify that original constraints survived recovery.
    assert recovered_state.constraints == contract

    # Verify that recovery was recorded.
    event_types = [
        event.event_type
        for event in recovered_state.execution_events
    ]

    assert "workflow_resumed" in event_types
    assert "workflow_completed" in event_types