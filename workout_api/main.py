from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from fastapi_pagination import add_pagination

from workout_api.atleta.controller import router as atleta_router
from workout_api.categorias.controller import router as categoria_router
from workout_api.centro_treinamento.controller import router as centro_router

app = FastAPI()

app.include_router(atleta_router)
app.include_router(categoria_router)
app.include_router(centro_router)

add_pagination(app)

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    body = await request.json()
    cpf = body.get("cpf", "desconhecido")
    return JSONResponse(
        status_code=status.HTTP_303_SEE_OTHER,
        content={"detail": f"Já existe um atleta cadastrado com o cpf: {cpf}"}
    )
