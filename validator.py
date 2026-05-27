from pydantic import BaseModel, Field
from typing import Optional

class StudentCreate(BaseModel):
    name:str = Field(min_length=2, max_length=50)
    age:int = Field(ge=18, le=30)
    cgpa:float = Field(le=10.00, ge=0.00)

class StudentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2,max_length=50)
    age: Optional[int] = Field(None,ge=18, le=30)
    cgpa: Optional[float] = Field(None, le=10.00, ge=0.00)

class StudentResponse(BaseModel):
    id:int
    name:str
    age:int
    cgpa:float

    class Config:
        from_attributes = True