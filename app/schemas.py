from pydantic import BaseModel, ConfigDict

class CatCreate(BaseModel):
    name: str
    age_months: int
    neutered: bool

class CatResponse(BaseModel):
    id: int
    name: str
    age_months: int
    neutered: bool
    status: str
    model_config = ConfigDict(from_attributes = True)

class UpdateCat(BaseModel):
    namee: str
    age_months: int
    neutered: bool

class AdopterCreate(BaseModel):
    name: str
    email: str

class AdopterResponse(BaseModel):
    id: int
    name: str
    email: str
    model_config = ConfigDict(from_attributes = True)

class AdoptionRequest(BaseModel):
    adopter_id: int