from fastapi import FastAPI, Depends, status, HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
from .database import get_db
from routes.cats import buscar_gato_ou_404
from routes.adopters import buscar_adotante_ou_404
from routes import cats,adopters

app = FastAPI(title = "AdotaMiau")

app.include_router(cats.router)
app.include_router(adopters.router)



SessionDep = Annotated[Session, Depends(get_db)]


@app.post("/cats/{cat_id}/adopter/{adopter_id})")
def adotar_gato(cat_id:int, id:int,session:SessionDep):
    gato = buscar_gato_ou_404(session,cat_id )
    adotante = buscar_adotante_ou_404(session, id)
    if gato.status != "available":
        raise HTTPException(status_code = status.HTTP_409_CONFLICT,
                            detail = "gato ja adotado")
    
    gato.adopter_id = adotante.id
    gato.status = "adopted"
    session.commit()
    session.refresh(gato)
    return gato











    


