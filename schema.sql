-- SecureCode v3.0 Database Schema
-- SQLite database for tracking incidents and CVEs

CREATE TABLE IF NOT EXISTS ai_ml_incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    source TEXT NOT NULL,  -- arxiv, owasp, twitter, hackernews, etc
    url TEXT,
    category TEXT,  -- prompt_injection, rag_security, model_security, etc
    severity TEXT CHECK(severity IN ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW')),
    cve_id TEXT,
    date_discovered DATE,
    description TEXT,
    notes TEXT,
    status TEXT DEFAULT 'candidate' CHECK(status IN ('candidate', 'validated', 'excluded', 'generated')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS cve_candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cve_id TEXT UNIQUE NOT NULL,
    cvss_score REAL,
    year INTEGER,
    category TEXT,  -- injection, xss, auth, crypto, ssrf, etc
    language TEXT,  -- python, javascript, java, go, php, etc
    framework TEXT,  -- django, flask, express, spring, etc
    has_exploit BOOLEAN DEFAULT 0,
    description TEXT,
    urls TEXT,  -- JSON array of reference URLs
    priority_score INTEGER DEFAULT 0,
    status TEXT DEFAULT 'candidate' CHECK(status IN ('candidate', 'selected', 'excluded', 'generated')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS generated_examples (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_type TEXT CHECK(source_type IN ('ai_ml_incident', 'cve', 'active_learning')),
    source_id TEXT,  -- References ai_ml_incidents.id or cve_candidates.cve_id
    file_path TEXT,
    status TEXT DEFAULT 'draft' CHECK(status IN ('draft', 'validated', 'expert_reviewed', 'published')),
    validation_score INTEGER,  -- 0-100
    validation_errors TEXT,  -- JSON array of validation issues
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_ai_ml_status ON ai_ml_incidents(status);
CREATE INDEX IF NOT EXISTS idx_ai_ml_category ON ai_ml_incidents(category);
CREATE INDEX IF NOT EXISTS idx_cve_status ON cve_candidates(status);
CREATE INDEX IF NOT EXISTS idx_cve_priority ON cve_candidates(priority_score DESC);
CREATE INDEX IF NOT EXISTS idx_examples_status ON generated_examples(status);
