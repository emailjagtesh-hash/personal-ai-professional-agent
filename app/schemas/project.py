from typing import Optional 
from pydantic import BaseModel,Field
class Project(BaseModel):
    name:str=Field(...,description="Project Title")
    description:Optional[str]=Field(None,description="Brief overview of what project does")
    technologies:list[str]=Field(
        default_factory=list,
        description="Language, frameworks and tools used in the project "
    )
    highlights:list[str]=Field(
        default_factory=list,
        description="Key features,metrics or technical outcomes"
    )
    url:Optional[str]=Field(None,description="Githup repository or live demo URL")
