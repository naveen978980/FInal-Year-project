from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Any, Optional
from uuid import uuid4


class ExecutionEvent(BaseModel):

    event_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    run_id: str

    agent: Optional[str] = None

    event_type: str

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    checkpoint_id: Optional[str] = None

    data: dict[str, Any] = Field(default_factory=dict)