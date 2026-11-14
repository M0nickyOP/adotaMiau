from fastapi import FastAPI, Depends, status, HTTPException
from typing import Annotated
from . import models, schemas
from sqlalchemy.orm import Session
from .database import get_db

app = FastAPI(title = "AdotaMiau")

SessionDep = Annotated[Session, Depends(get_db)]

def buscar_gato_ou_404(session: SessionDep, cat_id = id) -> models.Cat:
    cat = session.get(models.Cats, cat_id)
    if cat is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, 
                            detail = "gato nao cadastrado")
    return cat

def buscar_adotante_ou_404(session: SessionDep, adopter_id = id) -> models.Adopters:
    adopter = session.get(models.Adopters, adopter_id)
    if adopter is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, 
                            detail = "adotante nao cadastrado")
    return adopter

@app.post("/cats", status_code = status.HTTP_201_CREATED)
def cadastrar_gato(dados: schemas.CatCreate, session:SessionDep):
    new_cat = models.Cat(**dados.model_dump())
    session.add(new_cat)
    session.commit()
    session.refresh(new_cat)
    return new_cat

@app.get("/cats", response_model = schemas.CatResponse)
def listar_gatos(session: SessionDep):
    return session.query(models.Cats).all()

@app.get("/cats/{id}",response_model = schemas.CatResponse)
def buscar_gato(session: SessionDep, cat_id = id):
    return buscar_gato_ou_404(session, cat_id)

@app.delete("/cats{id}", status_code = status.HTTP_204_NO_CONTENT)
def deletar_gato(session:SessionDep, cat_id = id):
    cat = buscar_gato_ou_404(session,cat_id)
    session.delete(cat)
    session.commit

@app.put("/cats/{id}", response_model = schemas.CatResponse)
def alterar_gato(session:SessionDep, cat_id = id, cat_db = schemas.UpdateCat):
    alt_cat = buscar_gato_ou_404(session, cat_id)
    cat_db.name = alt_cat.name
    cat_db.age_months = alt_cat.age_months
    cat_db.neutered = alt_cat.neutered
    session.commit()
    session.refresh(cat_db)
    return cat_db

