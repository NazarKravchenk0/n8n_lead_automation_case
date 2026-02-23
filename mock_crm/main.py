from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Dict, Any
import itertools

app = FastAPI(title="Mock CRM API", version="1.0")

_seq = itertools.count(1000)
LEADS: Dict[str, Dict[str, Any]] = {}


class LeadIn(BaseModel):
    name: str | None = None
    email: EmailStr
    company: str | None = None
    message: str | None = None
    source: str | None = None
    score: int = 0
    qualified: bool = False


@app.post("/crm/leads")
def create_lead(payload: LeadIn) -> Dict[str, Any]:
    lead_id = f"CRM-{next(_seq)}"
    LEADS[lead_id] = {"id": lead_id, **payload.dict()}
    return {"id": lead_id, "status": "created"}


@app.get("/crm/leads/{lead_id}")
def get_lead(lead_id: str) -> Dict[str, Any]:
    lead = LEADS.get(lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead
