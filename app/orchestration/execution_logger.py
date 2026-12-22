from app.schemas.workflow import WorkflowState
from app.schemas.events import ExecutionEvent


class ExecutionLogger:

    def log_event(
        self,
        state: WorkflowState,
        event_type: str,
        agent: str = None,
        data: dict = None,
        checkpoint_id: str = None
    ):

        event = ExecutionEvent(
            run_id=state.run_id,
            agent=agent,
            event_type=event_type,
            checkpoint_id=checkpoint_id,
            data=data or {}
        )

        state.execution_events.append(event)

        print(
            f"[EVENT] {event_type} | "
            f"Agent: {agent or 'SYSTEM'}"
        )

        return event