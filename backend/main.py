"""
Digital menu QR code builder
"""

from fastapi import FastAPI
import import io
import base64
import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="digital-menu", description="Digital menu QR code builder")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "digital-menu"}


@app.get("/api/info")
async def info():
    return {"name": "digital-menu", "description": "Digital menu QR code builder"}
