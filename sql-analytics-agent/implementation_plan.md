# Implementation Plan

## Goal
Build the **AI-Powered SQL Analytics Agent** following the exact folder structure, tech stack, and behavior outlined.

## Critical Items
> [!IMPORTANT] All backend endpoints must validate SQL using **SQLGlot** and reject unsafe statements.
> [!IMPORTANT] LangGraph state graph must follow the specified node flow.
> [!IMPORTANT] JWT authentication must be enforced on protected routes.

## Proposed Changes

### Backend
| Action | File | Description |
|---|---|---|
| [NEW] | `backend/app/config.py` | Settings with Pydantic BaseSettings (env vars). |
| [NEW] | `backend/app/main.py` | FastAPI app creation, middleware, router inclusion. |
| [NEW] | `backend/app/api/__init__.py` | Package init. |
| [NEW] | `backend/app/api/routes/query.py` | POST `/api/query` – invoke LangGraph agent. |
| [NEW] | `backend/app/api/routes/schema.py` | GET `/api/schema` – return DB schema tree. |
| [NEW] | `backend/app/api/routes/history.py` | GET `/api/history` – return past queries per session. |
| [NEW] | `backend/app/api/routes/auth.py` | POST `/api/auth/token` – issue JWT. |
| [NEW] | `backend/app/api/middleware/auth_middleware.py` | Auth middleware verifying JWT. |
| [NEW] | `backend/app/api/middleware/logging_middleware.py` | Simple request/response logger. |
| [NEW] | `backend/app/agent/state.py` | TypedDict for LangGraph state (provided). |
| [NEW] | `backend/app/agent/graph.py` | Build `StateGraph` with nodes/edges per spec. |
| [NEW] | `backend/app/agent/nodes/intent_node.py` | Extract intent from user query. |
| [NEW] | `backend/app/agent/nodes/schema_node.py` | Retrieve schema context. |
| [NEW] | `backend/app/agent/nodes/sql_gen_node.py` | Generate SQL via LLM. |
| [NEW] | `backend/app/agent/nodes/validate_node.py` | Validate SQL with `validation_service`. |
| [NEW] | `backend/app/agent/nodes/execute_node.py` | Execute query via `db_service`. |
| [NEW] | `backend/app/agent/nodes/retry_node.py` | Handle retries on failure. |
| [NEW] | `backend/app/agent/nodes/summary_node.py` | Summarize results via LLM. |
| [NEW] | `backend/app/agent/prompts/*` | Prompt files for each node. |
| [NEW] | `backend/app/services/llm_service.py` | Anthropic client wrapper. |
| [NEW] | `backend/app/services/db_service.py` | SQLAlchemy engine (Postgres/SQLite) with read‑only execution. |
| [NEW] | `backend/app/services/schema_service.py` | Introspect DB schema using SQLAlchemy inspector. |
| [NEW] | `backend/app/services/validation_service.py` | SQLGlot validation, blacklist checks. |
| [NEW] | `backend/app/services/audit_service.py` | Log queries, user, timestamps. |
| [NEW] | `backend/app/models/request_models.py` | Pydantic request schemas. |
| [NEW] | `backend/app/models/response_models.py` | Pydantic response schemas. |
| [NEW] | `backend/app/utils/logger.py` | Central logger setup. |
| [NEW] | `backend/app/utils/helpers.py` | Small helper functions. |
| [NEW] | `backend/tests/*` | Basic unit tests for validation, schema, API. |

### Frontend
| Action | File | Description |
|---|---|---|
| [NEW] | `frontend/next.config.js` | Next.js config with env support. |
| [NEW] | `frontend/tailwind.config.js` | Tailwind CSS setup. |
| [NEW] | `frontend/tsconfig.json` | TypeScript config. |
| [NEW] | `frontend/package.json` | Dependencies (react, next, tailwind, axios, etc.). |
| [NEW] | `frontend/src/app/layout.tsx` | Root layout with global CSS. |
| [NEW] | `frontend/src/app/page.tsx` | Main chat page wrapper. |
| [NEW] | `frontend/src/components/ChatInterface.tsx` | Chat UI, includes SchemaExplorer, Results, etc. |
| [NEW] | `frontend/src/components/QueryInput.tsx` | Textarea + submit handling. |
| [NEW] | `frontend/src/components/ResultsTable.tsx` | Table with sorting, pagination, CSV export. |
| [NEW] | `frontend/src/components/SQLViewer.tsx` | Collapsible syntax‑highlighted SQL. |
| [NEW] | `frontend/src/components/SummaryCard.tsx` | Displays LLM summary. |
| [NEW] | `frontend/src/components/SchemaExplorer.tsx` | Sidebar tree of DB schema. |
| [NEW] | `frontend/src/components/LoadingSpinner.tsx` | Simple loader. |
| [NEW] | `frontend/src/components/ErrorBanner.tsx` | Error display. |
| [NEW] | `frontend/src/hooks/useQuery.ts` | Hook to call `/api/query`. |
| [NEW] | `frontend/src/hooks/useSchema.ts` | Hook to fetch schema tree. |
| [NEW] | `frontend/src/services/api.ts` | Axios client with JWT header. |
| [NEW] | `frontend/src/types/index.ts` | TypeScript interfaces for responses. |
| [NEW] | `frontend/src/utils/formatters.ts` | Helper for formatting numbers/dates. |

## Verification Plan
1. **Backend unit tests** – `pytest` runs `tests/` ensuring validation, DB connection, API responses.
2. **Integration test** – spawn FastAPI app, send a sample query, assert SQL returned and safe.
3. **Frontend build** – `npm run build` should succeed without type errors.
4. **End‑to‑end** – manual run via Docker Compose, verify UI can ask a question and display results.
5. **Security check** – ensure `validation_service` blocks prohibited statements.
6. **CI** – GitHub Actions runs lint, tests, and Docker build.

## Next Steps
- Generate backend files (config, main, API routes, services, agent graph). 
- Generate frontend scaffolding and core components. 
- Add minimal tests and CI config.

> [!NOTE] The following implementation will create functional stubs that can be expanded later.
