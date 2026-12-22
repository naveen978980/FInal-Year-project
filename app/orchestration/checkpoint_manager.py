import json
from pathlib import Path
from uuid import uuid4

from app.schemas.workflow import WorkflowState
from app.schemas.events import ExecutionEvent


class CheckpointManager:

    def __init__(self):
        # Directory where workflow checkpoints will be stored
        self.checkpoint_directory = Path("checkpoints")
        self.checkpoint_directory.mkdir(parents=True, exist_ok=True)

    def save_checkpoint(
        self,
        state: WorkflowState,
        checkpoint_id: str = None
    ) -> str:

        # Generate a checkpoint ID if one was not provided
        if checkpoint_id is None:
            checkpoint_id = str(uuid4())

        # Create a separate directory for this workflow run
        run_directory = self.checkpoint_directory / state.run_id
        run_directory.mkdir(parents=True, exist_ok=True)

        # Define the checkpoint JSON file
        checkpoint_file = run_directory / f"{checkpoint_id}.json"

        # Create the checkpoint-saved event
        event = ExecutionEvent(
            run_id=state.run_id,
            agent=state.current_agent,
            event_type="checkpoint_saved",
            checkpoint_id=checkpoint_id
        )

        # Add the event before saving the state
        state.execution_events.append(event)

        # Convert the workflow state into JSON-compatible data
        snapshot = state.model_dump(mode="json")

        # Store the checkpoint ID in metadata
        snapshot["metadata"]["checkpoint_id"] = checkpoint_id

        # Save the snapshot
        with open(checkpoint_file, "w", encoding="utf-8") as file:
            json.dump(snapshot, file, indent=4)

        print(f"[CHECKPOINT] Saved: {checkpoint_id}")

        return checkpoint_id

    def load_checkpoint(
        self,
        checkpoint_id: str,
        run_id: str
    ) -> WorkflowState:

        # Locate the requested checkpoint
        checkpoint_file = (
            self.checkpoint_directory
            / run_id
            / f"{checkpoint_id}.json"
        )

        # Check whether the checkpoint exists
        if not checkpoint_file.exists():
            raise FileNotFoundError(
                f"Checkpoint not found: {checkpoint_id}"
            )

        # Read the saved JSON snapshot
        with open(checkpoint_file, "r", encoding="utf-8") as file:
            snapshot = json.load(file)

        # Reconstruct the WorkflowState object
        state = WorkflowState.model_validate(snapshot)

        print(f"[CHECKPOINT] Loaded: {checkpoint_id}")

        return state