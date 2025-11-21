from pydantic import BaseModel
from typing import Optional, Dict

class AnalyzeRequest(BaseModel):
    text: str
    schema: Dict
    model: Optional[str] = None     # slow, medium, medium-2
    instructions: Optional[str] = None  # prompt custom
