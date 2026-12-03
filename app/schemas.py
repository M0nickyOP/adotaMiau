from pydantic import BaseModel, ConfigDict, Field

class CatCreate(BaseModel):
    name: str = Field(min_length=1) 
    age_months: int = Field(ge=0)
    neutered: bool

class CatResponse(BaseModel):
    id: int
    name: str
    age_months: int
    neutered: bool
    status: str
    model_config = ConfigDict(from_attributes = True)

class UpdateCat(BaseModel):
    name: str
    age_months: int
    neutered: bool

class AdopterCreate(BaseModel):
    name: str = Field(min_length=1) 
    email: str = Field(min_length=1) 

class AdopterResponse(BaseModel):
    id: int
    name: str
    email: str
    model_config = ConfigDict(from_attributes = True)

