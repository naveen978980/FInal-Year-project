from pydantic import BaseModel, Field
from typing import Any, Optional
from datetime import datetime
from uuid import uuid4
from app.schemas.events import ExecutionEvent


class WorkflowState(BaseModel):

    execution_events: list[ExecutionEvent] = Field(
    default_factory=list
)

    experiment_id: str = Field(default_factory=lambda: str(uuid4()))

    run_id: str = Field(default_factory=lambda: str(uuid4()))

    user_prompt: str

    agent_outputs: dict[str, Any] = Field(default_factory=dict)

    current_agent: Optional[str] = None

    execution_status: str = "pending"

    completed_agents: list[str] = Field(default_factory=list)

    created_at: datetime = Field(default_factory=datetime.utcnow)

    updated_at: datetime = Field(default_factory=datetime.utcnow)

    metadata: dict[str, Any] = Field(default_factory=dict)

    next_agent_index: int = 0