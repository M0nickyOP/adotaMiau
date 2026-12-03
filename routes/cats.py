from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from typing import Annotated
from app import models, schemas
from app.database import get_db


router = APIRouter()
SessionDep = Annotated[Session, Depends(get_db)]


def buscar_gato_ou_404(session: SessionDep, cat_id: int) -> models.Cat:
    cat = session.get(models.Cat, cat_id)
    if cat is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, 
                            detail = "gato nao cadastrado")
    return cat



@router.post("/cats", status_code = status.HTTP_201_CREATED, response_model = schemas.CatResponse)
def cadastrar_gato(dados: schemas.CatCreate, session:SessionDep):
    new_cat = models.Cat(**dados.model_dump())
    session.add(new_cat)
    session.commit()
    session.refresh(new_cat)
    return new_cat

@router.get("/cats", response_model = list[schemas.CatResponse])
def listar_gatos(session: SessionDep):
    return session.query(models.Cat).all()

@router.get("/cats/{id}",response_model = schemas.CatResponse)
def buscar_gato_pelo_id(session: SessionDep, cat_id: int):
    return buscar_gato_ou_404(session, cat_id)

@router.delete("/cats/{id}", status_code = status.HTTP_204_NO_CONTENT)
def deletar_gato(session:SessionDep, cat_id: int):
    cat = buscar_gato_ou_404(session,cat_id)
    session.delete(cat)
    session.commit()

@router.put("/cats/{id}", response_model=schemas.CatResponse)
def atualiza_gato(id:int,cat:schemas.UpdateCat,session:SessionDep):
    cat_db = buscar_gato_ou_404(session,id)
    cat_db.name = cat.name
    cat_db.age_months = cat.age_months
    cat_db.neutered = cat.neutered
    session.commit()
    session.refresh(cat_db)
    return cat_db

