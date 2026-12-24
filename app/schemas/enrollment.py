from pydantic import BaseModel, ConfigDict
from datetime import datetime
import uuid

class EnrollmentBase(BaseModel):
    user_id: uuid.UUID
    course_id: uuid.UUID 
      

class EnrollmentCreate(BaseModel):
    course_code: str
    course_title: str

class EnrollmentRead(EnrollmentBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
        
class EnrollmentUpdate(BaseModel):
    user_id: uuid.UUID | None = None
    course_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)