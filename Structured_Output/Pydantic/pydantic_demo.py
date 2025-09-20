from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] # Optional field
    email: EmailStr = Field(..., description="The email of the student", pattern=r'^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$') # Required field with description
    cgpa: float = Field(ge=0.0, le=4.0, default=0, description="Cgpa of student") # Field with constraints
    is_active: bool = True # Default value

new_student = {
    'name': 'Alice',
    'age': 22, # age: '22' Coerced to int by pydantic
    'email': 'alice@email.com',
    'cgpa': 3.8,
    # 'is_active': False # Optional, defaults to True
}
student = Student(**new_student)
student_dictionary = student.model_dump() # Convert to dictionary
student_json = student.model_dump_json() # Convert to JSON
print(student_dictionary)