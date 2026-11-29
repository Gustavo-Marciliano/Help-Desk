from fastapi import FastAPI

from app.routes.usuarios import router as usuarios_router
from app.routes.autenticacao import router as autenticacao_router
from app.routes.chamados import router as chamados_router

app = FastAPI()

app.include_router(usuarios_router)
app.include_router(autenticacao_router)
app.include_router(chamados_router)