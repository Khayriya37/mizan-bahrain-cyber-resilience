# Architecture and persistence
MIZAN runs as a single-user localhost process. No external connections, network scanning, account integration or credential storage.

    Browser (EN/AR, HTML + CSS + JS)
          | same-origin JSON on 127.0.0.1
    Python server.py (Host/Origin allowlist, payload validation, CSP)
          | engine.py = seeded discrete-event queue
          | advisory.py = transparent optional rules and bilingual report
          v SQLite (local application data, outside repository)

## Database schema
| Table | Columns | Purpose |
|---|---|---|
| organisations | id TEXT PRIMARY KEY, name TEXT, config TEXT, created TEXT | Immutable validated fictional configuration snapshots |
| studies | id TEXT PRIMARY KEY, kind TEXT, name TEXT, created TEXT, config TEXT, result TEXT | Simulation, experiment, comparison, sensitivity, JSON metrics and trial rows |
| reviews | id TEXT PRIMARY KEY, study_id TEXT FK, recommendation INTEGER, decision TEXT, rationale TEXT, created TEXT | Human research discussion record only |

Flow: validate configuration → seed event queue → model acknowledgment, escalation, approval, response, recovery → derive metrics → optional transparent recommendations → store immutable input and output with UTC timestamp → display, export and review. Trial seeds aligned for paired experiments. Exact units/model definitions appear in ENGINE.md. Confidence intervals quantify sampling within this model only.

Data integrity: SQLite transactions, validation, foreign key and enum constraints; values escaped in browser; CSV string formula prefixes neutralized. Confidentiality: no cloud, loopback, CSP and Host/Origin controls. Local database unencrypted. Availability: offline, no package downloads, data outside repo, JSON/CSV exports. Not suitable for exposed network or real sensitive data.

The browser does not run a language model. Advisory is rule-based and fully optional, and cannot approve or initiate actual operational decisions. Review log is an academic discussion aid, not authentication or production audit tooling.
