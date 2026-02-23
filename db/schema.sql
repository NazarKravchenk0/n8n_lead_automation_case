CREATE TABLE IF NOT EXISTS leads (
  id              SERIAL PRIMARY KEY,
  created_at      TIMESTAMP NOT NULL DEFAULT NOW(),
  name            TEXT,
  email           TEXT NOT NULL,
  company         TEXT,
  message         TEXT,
  source          TEXT,
  score           INTEGER NOT NULL DEFAULT 0,
  qualified       BOOLEAN NOT NULL DEFAULT FALSE,
  crm_id          TEXT
);

CREATE INDEX IF NOT EXISTS idx_leads_email ON leads(email);
CREATE INDEX IF NOT EXISTS idx_leads_created_at ON leads(created_at);
