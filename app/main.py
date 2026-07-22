from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Optional
from datetime import datetime, timezone
import unicodedata
import re

from app.database import init_db, get_conn
from app.models import Escalation, EscalationList


def _slugify(text: str) -> str:
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return text

app = FastAPI(
    title="Roma AI — Escalation Dashboard",
    description="API para gestionar conversaciones de WhatsApp que requieren intervención humana.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="app/templates")
templates.env.filters["slugify"] = _slugify


@app.on_event("startup")
def startup():
    init_db()


# ── UI ──────────────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM escalations WHERE status = 'pending' ORDER BY created_at DESC"
        ).fetchall()
        pending_count = conn.execute(
            "SELECT COUNT(*) FROM escalations WHERE status = 'pending'"
        ).fetchone()[0]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "escalations": [Escalation.from_row(r) for r in rows],
        "active_tab": "pending",
        "pending_count": pending_count,
    })


@app.get("/partials/rows", response_class=HTMLResponse)
def partial_rows(request: Request, status: str = "pending"):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM escalations WHERE status = ? ORDER BY created_at DESC",
            (status,),
        ).fetchall()

    return templates.TemplateResponse("partials/rows.html", {
        "request": request,
        "escalations": [Escalation.from_row(r) for r in rows],
    })


# ── API ──────────────────────────────────────────────────────────────────────

@app.get("/api/escalations", response_model=EscalationList)
def list_escalations(status: Optional[str] = Query(None, pattern="^(pending|resolved)$")):
    with get_conn() as conn:
        if status:
            rows = conn.execute(
                "SELECT * FROM escalations WHERE status = ? ORDER BY created_at DESC",
                (status,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM escalations ORDER BY created_at DESC"
            ).fetchall()

    escalations = [Escalation.from_row(r) for r in rows]
    return EscalationList(escalations=escalations, total=len(escalations))


@app.post("/api/escalations/{escalation_id}/resolve")
def resolve_escalation(escalation_id: int, request: Request):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM escalations WHERE id = ?", (escalation_id,)
        ).fetchone()

        if not row:
            raise HTTPException(status_code=404, detail="Escalación no encontrada")

        if row["status"] == "resolved":
            raise HTTPException(status_code=400, detail="La escalación ya está resuelta")

        resolved_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        conn.execute(
            "UPDATE escalations SET status = 'resolved', resolved_at = ? WHERE id = ?",
            (resolved_at, escalation_id),
        )
        updated = conn.execute(
            "SELECT * FROM escalations WHERE id = ?", (escalation_id,)
        ).fetchone()

    escalation = Escalation.from_row(updated)

    if request.headers.get("HX-Request"):
        with get_conn() as conn:
            pending_count = conn.execute(
                "SELECT COUNT(*) FROM escalations WHERE status = 'pending'"
            ).fetchone()[0]
        return templates.TemplateResponse("partials/resolve_response.html", {
            "request": request,
            "e": escalation,
            "pending_count": pending_count,
        })

    return escalation
