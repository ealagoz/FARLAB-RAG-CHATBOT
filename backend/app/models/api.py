# backend/app/models/api.py

from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

# Pydantic model (or "schema")
# It defines the structure for data being sent out by the API
class DocumentPublic(BaseModel):
    id: UUID
    filename: str
    file_type: str
    upload_date: datetime
    total_chunks: int 

    # This special configuration class tells Pydantic
    # that it's OK to create this model from a database object (ORM object)
    class Config:
        # Pydantic V1
        # orm_mode = True 
        # Pydantic V2
        from_attributes = True 

#  Explanation:
#    * BaseModel: This is the base class for all Pydantic models.
#    * The attributes (id, filename, etc.) define the fields and their types that will be in the JSON response. Pydantic handles
#      the validation.
#    * Config.from_attributes = True: This is the magic line that allows you to easily convert a SQLAlchemy model object directly
#      into this Pydantic model for an API response.