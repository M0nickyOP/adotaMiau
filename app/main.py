from fastapi import FastAPI, Depends, status, HTTPException
from typing import Annotated
from sqlalchemy.exc import IntegrityError
from . import models, schemas
from sqlalchemy.orm import Session
from .database import get_db

app = FastAPI(title = "AdotaMiau")

SessionDep = Annotated[Session, Depends(get_db)]

def buscar_gato_ou_404(session: SessionDep, cat_id = id) -> models.Cat:
    cat = session.get(models.Cat, cat_id)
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

@app.post("/cats", status_code = status.HTTP_201_CREATED, response_model = schemas.CatResponse)
def cadastrar_gato(dados: schemas.CatCreate, session:SessionDep):
    new_cat = models.Cat(**dados.model_dump())
    session.add(new_cat)
    session.commit()
    session.refresh(new_cat)
    return new_cat

@app.get("/cats", response_model = list[schemas.CatResponse])
def listar_gatos(session: SessionDep):
    return session.query(models.Cat).all()

@app.get("/cats/{id}",response_model = schemas.CatResponse)
def buscar_gato_pelo_id(session: SessionDep, cat_id = id):
    return buscar_gato_ou_404(session, cat_id)

@app.delete("/cats/{id}", status_code = status.HTTP_204_NO_CONTENT)
def deletar_gato(session:SessionDep, cat_id = id):
    cat = buscar_gato_ou_404(session,cat_id)
    session.delete(cat)
    session.commit()

@app.post("/adopters", status_code= status.HTTP_201_CREATED, response_model = schemas.AdopterResponse)
def cadastrar_adotante (dados: schemas.AdopterCreate, session:SessionDep):
    new_adopter = models.Adopters(**dados.model_dump())
    session.add(new_adopter)
    session.commit()
    session.refresh(new_adopter)
    return new_adopter

@app.get("/adopters", response_model = list[schemas.AdopterResponse])
def listar_adotantes(session:SessionDep):
    return session.query(models.Adopters).all()

@app.get("/adopters/{id}", response_model= schemas.AdopterResponse)
def buscar_adotante_pelo_id(session:SessionDep, adopter_id = id):
    return buscar_adotante_ou_404(session, adopter_id)

@app.delete("/adopters/{id}", status_code = status.HTTP_204_NO_CONTENT)
def deletar_adotante (session:SessionDep, adopter_id = id):
    adopter = buscar_adotante_ou_404(session,adopter_id)
    session.delete(adopter)
    session.commit()


@app.post("/cats/{id}/adopt",response_model = schemas.CatResponse)
def adotar_gato (session:SessionDep, adopter_id = schemas.AdoptionRequest):
    adopter = buscar_adotante_ou_404(session, adopter_id)
    

    


