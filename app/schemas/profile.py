from typing import Optional
from pydantic import BaseModel,Field
from app.schemas.education import Education
from app.schemas.experience import Experience
from app.schemas.project import Project
from app.schemas.achievement import Achievement
class ProfessionalProfile(BaseModel):
    full_name:str=Field(...,description="Name of the person")
    headline:Optional[str]=Field(None,description="Position Held by the Candidate currently")
    email:Optional[str]=Field(None,description="Contact email of the Candidate")
    phone:Optional[str]=Field(None,description="Contact Phone number of the candidate")
    links:list[str]=Field(default_factory=list,description="Portfolio, Github or LinkedIn profike")
    skills:list[str]=Field(default_factory=list,description="Techinal and soft skills")
    education:list[Education]=Field(default_factory=list,description="Academic Background")
    experience:list[Experience]=Field(default_factory=list,description="Work and Internship experience")
    projects:list[Project]=Field(default_factory=list,description="Personal or academic projects")
    summary:str|None=None
    achievements:list[Achievement]=Field(default_factory=list)
