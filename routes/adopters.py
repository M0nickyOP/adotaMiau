from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import Annotated
from app import models, schemas
from app.database import get_db



router = APIRouter()
SessionDep = Annotated[Session, Depends(get_db)]

router = APIRouter(prefix="/adopters", tags=["adopters"])


def buscar_adotante_ou_404(session: SessionDep, adopter_id = id) -> models.Adopters:
    adopter = session.get(models.Adopters, adopter_id)
    if adopter is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, 
                            detail = "adotante nao cadastrado")
    return adopter

@router.post("/adopters", status_code= status.HTTP_201_CREATED, response_model = schemas.AdopterResponse)
def cadastrar_adotante (dados: schemas.AdopterCreate, session:SessionDep):
    new_adopter = models.Adopters(**dados.model_dump())
    session.add(new_adopter)
    try: 
     session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code = status.HTTP_409_CONFLICT,
                            detail  = "Email ja cadastrado")
    session.refresh(new_adopter)
    return new_adopter
        
    

@router.get("/adopters", response_model = list[schemas.AdopterResponse])
def listar_adotantes(session:SessionDep):
    return session.query(models.Adopters).all()

@router.get("/adopters/{id}", response_model= schemas.AdopterResponse)
def buscar_adotante_pelo_id(session:SessionDep, adopter_id = id):
    return buscar_adotante_ou_404(session, adopter_id)

@router.delete("/adopters/{id}", status_code = status.HTTP_204_NO_CONTENT)
def deletar_adotante (session:SessionDep, adopter_id = id):
    adopter = buscar_adotante_ou_404(session,adopter_id)
    session.delete(adopter)
    session.commit()
