from pydantic import BaseModel, Field

class QuestionIn(BaseModel):
    question: str = Field(min_length=5)