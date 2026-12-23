from app.orchestration.engine import WorkflowEngine


def test_real_agents_complete_workflow():
    """
    Verify that the actual Qwen-powered agents can execute
    the complete workflow without simulated agents.
    """

    engine = WorkflowEngine()

    prompt = (
        "Find three smartphones under ₹30,000. "
        "Compare their camera and battery performance. "
        "Exclude refurbished phones."
    )

    # Execute the workflow using the real registered agents.
    state = engine.execute_workflow(user_prompt=prompt)

    # Verify that the workflow completed successfully.
    assert state.execution_status == "completed"

    # Verify that all three agents executed.
    assert "Research Agent" in state.completed_agents
    assert "Analysis Agent" in state.completed_agents
    assert "Report Agent" in state.completed_agents

    # Verify that each agent produced an output.
    assert "Research Agent" in state.agent_outputs
    assert "Analysis Agent" in state.agent_outputs
    assert "Report Agent" in state.agent_outputs

    # Verify that execution events were recorded.
    assert len(state.execution_events) > 0