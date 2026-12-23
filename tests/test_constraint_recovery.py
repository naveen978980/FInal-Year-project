from app.schemas.constraints import Constraint, ConstraintContract
from app.schemas.workflow import WorkflowState
from app.orchestration.checkpoint_manager import CheckpointManager


def test_constraints_survive_checkpoint_recovery(tmp_path):
    # Create a temporary checkpoint directory for this test.
    manager = CheckpointManager()
    manager.checkpoint_directory = tmp_path

    # Create the original constraint contract.
    contract = ConstraintContract(
        original_prompt="Find five smartphones under ₹30,000. Exclude refurbished phones.",
        constraints=[
            Constraint(
                id="C1",
                description="Find five smartphones",
                type="quantity",
                value=5
            ),
            Constraint(
                id="C2",
                description="Maximum budget is ₹30,000",
                type="budget",
                value=30000
            ),
            Constraint(
                id="C3",
                description="Exclude refurbished phones",
                type="exclusion",
                value="refurbished"
            )
        ]
    )

    # Create workflow state containing the contract.
    state = WorkflowState(
        user_prompt=contract.original_prompt,
        constraints=contract
    )

    # Save and reload the checkpoint.
    checkpoint_id = manager.save_checkpoint(state)

    recovered_state = manager.load_checkpoint(
        checkpoint_id,
        state.run_id
    )

    # Verify that the original constraints were preserved.
    assert recovered_state.constraints == contract
    assert recovered_state.constraints.original_prompt == contract.original_prompt
    assert len(recovered_state.constraints.constraints) == 3

    print("\nConstraint preservation test passed!")