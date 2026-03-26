from fastapi import FastAPI
from routes import auth, proofs

app = FastAPI()

app.include_router(auth.router)
app.include_router(proofs.router)

from fastapi import FastAPI
from routes import proofs   # importer ton fichier

app = FastAPI()

app.include_router(proofs.router)