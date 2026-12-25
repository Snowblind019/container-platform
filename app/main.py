import logging
import os
import socket
from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

log = logging.getLogger("uvicorn.error")

APP_VERSION = os.environ.get("APP_VERSION", "dev")
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = int(os.environ.get("DB_PORT", "5432"))
DB_NAME = os.environ.get("DB_NAME", "statusboard")
DB_USER = os.environ.get("DB_USER", "statusboard")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_PASSWORD_FILE = os.environ.get("DB_PASSWORD_FILE", "")

app = FastAPI(title="statusboard")


class IncidentIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    severity: str = Field(default="minor", pattern="^(minor|major|critical)$")


def connect():
    password = DB_PASSWORD
    if DB_PASSWORD_FILE:
        password = Path(DB_PASSWORD_FILE).read_text().strip()
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=password,
        connect_timeout=2,
        row_factory=dict_row,
    )


@app.exception_handler(psycopg.Error)
@app.exception_handler(OSError)
def database_error(request, exc):
    log.warning("database problem on %s: %s", request.url.path, exc)
    return JSONResponse(status_code=503, content={"detail": "database unavailable"})


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    with connect() as conn:
        conn.execute("SELECT 1")
    return {"status": "ready"}


@app.get("/version")
def version():
    return {"version": APP_VERSION, "host": socket.gethostname()}


@app.get("/incidents")
def list_incidents():
    with connect() as conn:
        return conn.execute(
            "SELECT * FROM incidents ORDER BY id DESC LIMIT 100"
        ).fetchall()


@app.post("/incidents", status_code=201)
def create_incident(incident: IncidentIn):
    with connect() as conn:
        return conn.execute(
            "INSERT INTO incidents (title, severity) VALUES (%s, %s) RETURNING *",
            (incident.title, incident.severity),
        ).fetchone()


@app.post("/incidents/{incident_id}/resolve")
def resolve_incident(incident_id: int):
    with connect() as conn:
        row = conn.execute(
            """
            UPDATE incidents
            SET status = 'resolved', resolved_at = now()
            WHERE id = %s AND status <> 'resolved'
            RETURNING *
            """,
            (incident_id,),
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="no open incident with that id")
    return row
