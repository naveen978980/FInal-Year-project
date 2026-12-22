from app.schemas.workflow import WorkflowState
from datetime import datetime, timezone
from typing import Any
from app.schemas.constraints import ConstraintContract


class StateManager:

    def create_state(
    self,
    user_prompt: str,
    constraints: ConstraintContract = None
    ):
    # Create workflow state with the original user constraints.
        return WorkflowState(
        user_prompt=user_prompt,
        constraints=constraints
    )

    def update_agent_output(
        self,
        state: WorkflowState,
        agent_name: str,
        output: Any
    ) -> WorkflowState:

        state.agent_outputs[agent_name] = output

        state.completed_agents.append(agent_name)

        state.updated_at = datetime.now(timezone.utc)

        return state

    def set_current_agent(
        self,
        state: WorkflowState,
        agent_name: str
    ) -> WorkflowState:

        state.current_agent = agent_name

        state.updated_at = datetime.now(timezone.utc)

        return state

    def update_status(
        self,
        state: WorkflowState,
        status: str
    ) -> WorkflowState:

        state.execution_status = status

        state.updated_at = datetime.now(timezone.utc)

        return state