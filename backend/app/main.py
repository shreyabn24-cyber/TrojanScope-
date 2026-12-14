"""Honest Phase 1 API scaffold; no audit or model-loading logic."""
from __future__ import annotations

import csv
import json
import logging
import os
import uuid
from datetime import UTC, datetime
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")


class Settings(BaseModel):
    secret_key: str = "development-only-change-me"
    database_url: str = "sqlite:///./trojanscope.db"
    model_dir: str = "./models/official"
    frontend_origin: str = "http://127.0.0.1:5173"


settings = Settings(
    secret_key=os.getenv("SECRET_KEY", "development-only-change-me"),
    database_url=os.getenv("DATABASE_URL", "sqlite:///./trojanscope.db"),
    model_dir=os.getenv("MODEL_DIR", "./models/official"),
)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("trojanscope.api")
app = FastAPI(title="TrojanScope API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_origin],
                   allow_credentials=True, allow_methods=["GET"], allow_headers=["*"])


@app.middleware("http")
async def request_context(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
    timestamp = datetime.now(UTC).isoformat()
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    logger.info("request_id=%s timestamp=%s method=%s path=%s status=%s",
                request_id, timestamp, request.method, request.url.path, response.status_code)
    return response


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/resources")
def resources() -> list[dict]:
    path = ROOT / "frontend" / "src" / "data" / "resources.json"
    return json.loads(path.read_text(encoding="utf-8"))


@app.get("/api/status")
def status() -> dict[str, str | bool]:
    return {"phase": "1", "status": "research and planning complete; development starting",
            "measured": False, "message": "No results yet."}


@app.get("/api/data/manifest")
def data_manifest() -> list[dict[str, str]]:
    path = ROOT / "data" / "manifest.csv"
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))
