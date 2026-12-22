from app.schemas.workflow import WorkflowState
from datetime import datetime
from typing import Any


class StateManager:

    def create_state(self, user_prompt: str) -> WorkflowState:

        return WorkflowState(
            user_prompt=user_prompt
        )

    def update_agent_output(
        self,
        state: WorkflowState,
        agent_name: str,
        output: Any
    ) -> WorkflowState:

        state.agent_outputs[agent_name] = output

        state.completed_agents.append(agent_name)

        state.updated_at = datetime.utcnow()

        return state

    def set_current_agent(
        self,
        state: WorkflowState,
        agent_name: str
    ) -> WorkflowState:

        state.current_agent = agent_name

        state.updated_at = datetime.utcnow()

        return state

    def update_status(
        self,
        state: WorkflowState,
        status: str
    ) -> WorkflowState:

        state.execution_status = status

        state.updated_at = datetime.utcnow()

        return state