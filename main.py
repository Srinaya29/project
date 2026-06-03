from fastapi import FastAPI
from pydantic import BaseModel
import hashlib
import secrets

app = FastAPI()


# Request model
class TextRequest(BaseModel):
    text: str


# Welcome endpoint
@app.get("/")
def welcome():
    return {
        "message": "Welcome to FastAPI Application. Developed by Srinaya"
    }


# Existing token generation endpoint
@app.get("/generate")
def generate():
    return {
        "token": secrets.token_hex(16)
    }


# New checksum endpoint
@app.post(
    "/checksum",
    summary="Generate checksum",
    description="Accepts text input and returns MD5 checksum"
)
def checksum(request: TextRequest):
    checksum_value = hashlib.md5(
        request.text.encode()
    ).hexdigest()

    return {
        "text": request.text,
        "checksum": checksum_value
    }