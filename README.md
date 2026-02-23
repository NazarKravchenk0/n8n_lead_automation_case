# Lead Capture & Qualification (n8n) — Public Case Project

This is a **public** demo project showing a practical automation workflow built with **n8n**:
- Receive leads via **Webhook**
- Validate & normalize lead data (email, company, message)
- Score/qualify the lead (simple rules; optional LLM step is clearly separated)
- Store lead in a database (PostgreSQL)
- Create a record in a mock CRM (REST API)
- Notify sales via Telegram/Slack (placeholders)
- Send confirmation email (via SMTP/Mailhog in demo)

> Everything uses mock/demo services and fake data. Safe to publish on GitHub.

---

## What you get in this ZIP
- `workflows/lead_capture_qualification.json` — n8n workflow export (importable)
- `mock_crm/` — simple FastAPI service to simulate CRM/Helpdesk API
- `db/schema.sql` — Postgres schema for storing leads
- `docker-compose.yml` — one-command local run (n8n + Postgres + Mailhog + mock CRM)
- `.env.example` — environment variables template

---

## Quick start (Docker)
1) Install Docker Desktop
2) In this folder:
```bash
cp .env.example .env
docker compose up -d
```

Open:
- n8n UI: http://localhost:5678
- Mailhog UI (emails inbox): http://localhost:8025
- mock CRM API: http://localhost:9000/docs

Default n8n login (set in `.env`):
- user: `admin@example.com`
- pass: `admin123`

---

## Import the workflow
1) Open n8n UI
2) Workflows → Import from File
3) Select: `workflows/lead_capture_qualification.json`
4) Open the workflow and set credentials:
   - Postgres (preconfigured via docker compose; see `.env`)
   - SMTP (Mailhog; see `.env`)

---

## How to send a test lead
The workflow starts with a Webhook node. After activation, copy the webhook URL from the node and run:

```bash
curl -X POST "<YOUR_WEBHOOK_URL>" \
  -H "Content-Type: application/json" \
  -d '{
    "name":"John Doe",
    "email":"john@acme.com",
    "company":"Acme Ltd",
    "message":"We need automation for inbound leads and CRM sync.",
    "source":"website_form"
  }'
```

Expected results:
- Lead stored in Postgres (`leads` table)
- CRM record created in mock API
- Confirmation email delivered to Mailhog inbox
- (Optional) Notification nodes can be enabled/configured

---

## Qualification logic (public-safe)
Qualification is done by **simple scoring rules** (no proprietary prompts):
- +2 if company provided
- +2 if message length > 40
- +2 if email domain is business-like (not gmail/yahoo)
- +1 if source is `website_form`

`qualified` if score >= 5.

You can swap in an LLM classification step later (OpenAI node) without changing the architecture.

---

## Folder structure
```text
n8n_lead_automation_case/
├── workflows/
│   └── lead_capture_qualification.json
├── mock_crm/
│   ├── main.py
│   └── requirements.txt
├── db/
│   └── schema.sql
├── docker-compose.yml
└── .env.example
```

---

## Notes for public GitHub
- Do not commit `.env` (it is ignored by default)
- Use mock API + fake data (already done)
- If you add real tokens later: GitHub Secrets / Vault / Doppler, etc.
