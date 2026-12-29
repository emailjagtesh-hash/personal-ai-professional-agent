from pydantic import BaseModel,StringConstraints
from typing import Annotated
class ChatRequest(BaseModel):
        question:Annotated[str,StringConstraints(strip_whitespace=True,min_length=1,max_length=1000)]
        session_id:str |None=None
class ChatResponse(BaseModel):
        session_id:str
        answer:str     
        