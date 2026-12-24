from pydantic import BaseModel,Field
from typing import Literal


class ComplaintIn(BaseModel):
    complaint:str=Field(min_length=5)

class TriageResult(BaseModel):
    category:Literal["Electrical","Mechanical","Sensor","Unknown"]
    priority:Literal["High","Medium","Low"]
    reason: str = Field(description="One sentence explaining why this category and priority were chosen")
