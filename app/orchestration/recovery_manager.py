from app.schemas.workflow import WorkflowState
from app.orchestration.checkpoint_manager import CheckpointManager


class RecoveryManager:

    def __init__(self):

        self.checkpoint_manager = CheckpointManager()

    def recover_workflow(
        self,
        checkpoint_id: str,
        run_id: str
    ) -> WorkflowState:

        print("\n========== RECOVERY STARTED ==========")

        recovered_state = (
            self.checkpoint_manager.load_checkpoint(
                checkpoint_id,
                run_id
            )
        )

        recovered_state.execution_status = "recovering"

        print("[RECOVERY] Workflow state restored.")

        print(
            "[RECOVERY] Completed agents:",
            recovered_state.completed_agents
        )

        print(
            "[RECOVERY] Next agent index:",
            recovered_state.next_agent_index
        )

        return recovered_state