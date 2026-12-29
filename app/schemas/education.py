from pydantic import BaseModel,Field
from typing import Optional
class Education(BaseModel):
    institution:str=Field(...,description="Name of the University,college or school ")
    degree:str=Field(...,description="Degree earned or pursued ( eg,B.S, M.S)")
    field_of_study:Optional[str]=Field(None,description="Major or concentration(eg computer science,political science)")
    start_date:Optional[str]=Field(None,description="Start date or year(eg 12/23/2026 or 2024)")
    end_date:Optional[str]=Field(None,description="End date or year(eg 1/27/2027 or 2028)")
    gpa:Optional[float]=Field(None,description="GPA on 4.0 scale if listed")

