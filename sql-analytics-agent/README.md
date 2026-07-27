# AI-Powered SQL Analytics Agent

A full‑stack application that lets users ask natural‑language questions about their data and receive:
- The generated SQL statement
- Query results
- A concise business‑focused summary

The solution combines:
- **Frontend** – Next.js (React) + Tailwind CSS
- **Backend** – FastAPI + LangChain / LangGraph
- **LLM** – Anthropic Claude sonnet‑4‑6 via the official API
- **SQL safety** – SQLGlot validation to block destructive statements
- **Database** – PostgreSQL (production) and SQLite (dev fallback)
- **Auth** – JWT (OAuth2 ready)
- **Observability** – optional Prometheus + Grafana
- **CI/CD** – GitHub Actions with Docker build & test

## Project Structure
```
sql-analytics-agent/
├─ frontend/                # Next.js React app
│  ├─ public/
│  └─ src/
│     ├─ app/
│     ├─ components/
│     ├─ hooks/
│     ├─ services/
│     ├─ types/
│     └─ utils/
├─ backend/                 # FastAPI Python service
│  ├─ app/
│  │  ├─ api/
│  │  ├─ agent/
│  │  ├─ models/
│  │  ├─ services/
│  │  └─ utils/
│  ├─ tests/
│  ├─ Dockerfile
│  └─ requirements.txt
├─ docker‑compose.yml
├─ .github/workflows/ci.yml
├─ .gitignore
└─ README.md
```