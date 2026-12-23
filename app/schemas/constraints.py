from pydantic import BaseModel, Field
from typing import Any, Literal


class Constraint(BaseModel):
    id: str
    description: str
    type: Literal["quantity", "budget", "comparison", "exclusion", "other"]
    value: Any
    required: bool = True


class ConstraintContract(BaseModel):
    original_prompt: str
    constraints: list[Constraint] = Field(default_factory=list)
    contract_version: str = "1.0"