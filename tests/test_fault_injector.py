from app.schemas.workflow import WorkflowState
from app.injection.fault_injector import FaultInjector


def main():

    # Create a sample workflow state
    state = WorkflowState(
        user_prompt=(
            "Find smartphones under 30000 "
            "and compare camera and battery."
        )
    )

    # Add sample Research Agent output
    state.agent_outputs["Research Agent"] = (
        "Only consider smartphones under 30000. "
        "Compare camera and battery."
    )

    # Create the fault injector
    injector = FaultInjector()

    # -----------------------------------------
    # TEST 1: CONTEXT TRUNCATION
    # -----------------------------------------

    print("\n========== TEST 1 ==========")

    state = injector.inject_context_truncation(
        state,
        target_agent="Research Agent"
    )

    print("Research Output:", state.agent_outputs["Research Agent"])

    # -----------------------------------------
    # TEST 2: ALTERED HANDOFF
    # -----------------------------------------

    print("\n========== TEST 2 ==========")

    # Restore sample output for the second test
    state.agent_outputs["Research Agent"] = (
        "Only consider smartphones under 30000."
    )

    state = injector.inject_altered_handoff(
        state,
        source_agent="Research Agent",
        altered_content=(
            "Consider smartphones under 50000."
        )
    )

    print("Modified Output:", state.agent_outputs["Research Agent"])

    # -----------------------------------------
    # DISPLAY FAULT HISTORY
    # -----------------------------------------

    print("\n========== FAULT HISTORY ==========")

    for fault in injector.get_fault_history():
        print(fault["fault_type"], "|", fault["status"])


if __name__ == "__main__":
    main()