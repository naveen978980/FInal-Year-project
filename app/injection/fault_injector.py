from typing import Any

from app.schemas.workflow import WorkflowState


class FaultInjector:

    def __init__(self):
        # Store information about injected faults
        self.injected_faults = []

    # --------------------------------------------------
    # FAULT 1: CONTEXT TRUNCATION
    # --------------------------------------------------

    def inject_context_truncation(
        self,
        state: WorkflowState,
        target_agent: str
    ) -> WorkflowState:

        print("\n[FAULT INJECTOR] Context truncation triggered.")

        # Check whether the target agent's information exists
        if target_agent not in state.agent_outputs:

            print(
                f"[FAULT INJECTOR] No previous output found "
                f"for {target_agent}."
            )

            return state

        # Save the original output for experiment tracking
        original_output = state.agent_outputs[target_agent]

        # Simulate context loss by removing the previous output
        state.agent_outputs[target_agent] = ""

        # Record the injected fault
        fault_record = {
            "fault_type": "context_truncation",
            "target_agent": target_agent,
            "original_output": original_output,
            "status": "injected"
        }

        self.injected_faults.append(fault_record)

        print(
            f"[FAULT INJECTOR] Context removed from "
            f"{target_agent}."
        )

        return state

    # --------------------------------------------------
    # FAULT 2: ALTERED HANDOFF
    # --------------------------------------------------

    def inject_altered_handoff(
        self,
        state: WorkflowState,
        source_agent: str,
        altered_content: Any
    ) -> WorkflowState:

        print("\n[FAULT INJECTOR] Altered handoff triggered.")

        # Check whether the source agent has produced output
        if source_agent not in state.agent_outputs:

            print(
                f"[FAULT INJECTOR] No output found "
                f"for {source_agent}."
            )

            return state

        # Preserve the original output
        original_output = state.agent_outputs[source_agent]

        # Replace the original output with altered content
        state.agent_outputs[source_agent] = altered_content

        # Record the injected fault
        fault_record = {
            "fault_type": "altered_handoff",
            "source_agent": source_agent,
            "original_output": original_output,
            "altered_output": altered_content,
            "status": "injected"
        }

        self.injected_faults.append(fault_record)

        print(
            f"[FAULT INJECTOR] Handoff from "
            f"{source_agent} has been altered."
        )

        return state

    # --------------------------------------------------
    # FAULT HISTORY
    # --------------------------------------------------

    def get_fault_history(self):

        return self.injected_faults