from typing import Optional
from pydantic import BaseModel, Field
class Achievement(BaseModel):
    title: str = Field(..., description="Title or name of the achievement")
    description: str = Field(..., description="Details explaining the achievement and its impact")
    category: Optional[str] = Field(None, description="Category of the achievement (e.g., Academic, Technical, Leadership)")