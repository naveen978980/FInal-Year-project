from app.orchestration.engine import WorkflowEngine


def main():

    user_prompt = (
        "Find smartphones under 30000 "
        "and compare camera and battery."
    )

    workflow_engine = WorkflowEngine()

    # Execute workflow with altered handoff
    final_state = workflow_engine.execute_workflow(
        user_prompt=user_prompt,
        fault_type="context_truncation",
        fault_target_agent="Research Agent"
    )    

    print("\n========== FINAL OUTPUT ==========")

    print(final_state.agent_outputs["Report Agent"])

    print("\n========== INJECTED FAULTS ==========")

    print(final_state.metadata.get("injected_faults", []))

    print("\n========== EXECUTION HISTORY ==========")

    for event in final_state.execution_events:
        print(event.event_type, "|", event.agent or "SYSTEM")


if __name__ == "__main__":
    main()