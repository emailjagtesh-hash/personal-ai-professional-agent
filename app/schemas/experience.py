from typing import Optional
from pydantic import BaseModel,Field
class Experience(BaseModel):
    company:str=Field(...,description="Company or Organization Name")
    role:str=Field(...,description="Job Title or position")
    location:Optional[str]=Field(None,description="City, state or remote")
    start_date:Optional[str]=Field(None,description="Start date for eg(june 2025)")
    end_date:Optional[str]=Field(None,description="End date or present")
    responsibilities:list[str]=Field(default_factory=list,
                                     description="Key duties handle and project that person worked")
    achievements:list[str]=Field(default_factory=list,
                                 description="Any relevant achievement by the candidate like promotion in the job," \
                                 "or solved a problem during the tenure that lead to appraisal")