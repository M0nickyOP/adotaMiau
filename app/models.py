from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship, Mapped
from .database import Base


class Adopters(Base):
    __tablename__ = "adopters"
    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)
    email = Column(String,unique = True, nullable = False )

    
class Cat(Base):
    __tablename__ = "cats"
    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)
    age_months = Column(Integer, nullable = False)
    neutered = Column(Boolean, nullable = False)
    status = Column(String, default = "available")
    adopter_id = Column(Integer, ForeignKey ("adopters.id"), nullable = True )