from fastapi import APIRouter, UploadFile
import hashlib
from datetime import datetime

router = APIRouter()

@router.post("/proofs")
async def upload_proof(file: UploadFile):
    content = await file.read()

    # Générer un hash pour garantir l'authenticité
    file_hash = hashlib.sha256(content).hexdigest()

    return {
        "message": "preuve enregistrée",
        "hash": file_hash,
        "timestamp": datetime.utcnow()
    }