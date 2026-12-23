import pytest

from app.orchestration.engine import (
    WorkflowEngine,
    SimulatedCrash
)


def test_real_agents_recover_after_crash():

    # Initialise the actual workflow engine and Qwen agents.
    engine = WorkflowEngine()

    prompt = (
        "Find three smartphones under ₹30,000. "
        "Compare their camera and battery performance. "
        "Exclude refurbished phones."
    )

    # Simulate a crash immediately after the Research Agent.
    with pytest.raises(SimulatedCrash) as crash_info:

        engine.execute_workflow(
            user_prompt=prompt,
            simulate_crash_after="Research Agent"
        )

    # Retrieve recovery information from the crash.
    checkpoint_id = crash_info.value.checkpoint_id
    run_id = crash_info.value.run_id

    print("\n[TEST] Crash detected successfully.")
    print("[TEST] Checkpoint ID:", checkpoint_id)
    print("[TEST] Run ID:", run_id)

    # Resume execution using the actual agents.
    recovered_state = engine.resume_workflow(
        checkpoint_id=checkpoint_id,
        run_id=run_id
    )

    # Verify successful recovery.
    assert recovered_state.execution_status == "completed"

    # Verify all agents completed.
    assert recovered_state.completed_agents == [
        "Research Agent",
        "Analysis Agent",
        "Report Agent"
    ]

    # Verify outputs exist.
    assert len(recovered_state.agent_outputs) == 3

    # Verify recovery event was recorded.
    event_types = [
        event.event_type
        for event in recovered_state.execution_events
    ]

    assert "workflow_resumed" in event_types
    assert "workflow_completed" in event_types

        # Count successful completion events for each agent.
    completion_counts = {
        agent_name: sum(
            1
            for event in recovered_state.execution_events
            if event.event_type == "agent_completed"
            and event.agent == agent_name
        )
        for agent_name in [
            "Research Agent",
            "Analysis Agent",
            "Report Agent"
        ]
    }

    # Each agent should have exactly one completion event.
    assert completion_counts == {
        "Research Agent": 1,
        "Analysis Agent": 1,
        "Report Agent": 1
    }

    print("[TEST] Exactly-once completion events verified.")

    print("\n[TEST] Real-agent recovery successful.")