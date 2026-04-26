from dataclasses import dataclass
from pydantic import BaseModel

@dataclass
class UserContext:
    username: str

class EmptyArgs(BaseModel):
    """Empty model to satisfy Pydantic validation for tools with no parameters."""
    pass