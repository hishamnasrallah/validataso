Project Specification – FastAPI-Based Survey & Chat Platform (MVP)

⸻

1. Purpose & Scope

Build a containerised, cloud-ready platform that allows end-users to register (or sign-in via OAuth), subscribe to one of three service tiers, generate AI-driven surveys and chats, and view results through a lightweight Streamlit front-end. All traffic is handled by a FastAPI application with aggressive event logging to PostgreSQL. The deliverable is an MVP suitable for demo and internal testing, packaged via Docker Compose with a conversion script to a Kubernetes Helm chart.

⸻

2. Personas & Primary Use-Cases

Persona Goals Typical Actions
Anonymous Visitor Try basic features, convert to Free user View landing page, request account creation
Free User (default) Evaluate core offering at no cost OAuth/Email login, run limited surveys/chats
Standard Subscriber Run moderate surveys with higher quotas Upgrade plan, create/manage multiple surveys
Pro Subscriber Heavy daily surveys, priority chat throughput Manage teams, export data
Admin Operate, audit, debug system CRUD on any resource, view logs, change config

Edge-cases to cover:
• Duplicate e-mail during registration
• OAuth disconnects (token expired, revoked)
• User deletes account while invoices pending
• Concurrent chat completions on same session_id
• Survey generation failure from LLM (retry & fall-back prompt)

⸻

3. Functional Requirements

3.1 Account & Auth
• Email+Password flow with hashing (argon2).
• OAuth 2.0 via Authlib for Google, Apple, Twitter, GitHub, Facebook, Instagram.
• JWT access & refresh tokens (15 min / 30 day by default).
• Admin-only endpoints guarded by role claim.

3.2 Subscription & Billing
• Three tiers: free (default), standard, pro.
• Webhook-style /invoices/webhook endpoint to receive external payment provider events.
• Automatic downgrade when invoices fail after configurable grace period.
• Idempotent invoicing (protect against duplicate payment events).

3.3 Survey Generator
• POST /surveys/meta-prompt → stores raw user intent; returns meta_prompt_id.
• POST /surveys/{meta_prompt_id}/questions → calls OpenAI ChatCompletion with structured-output prompt; stores survey & survey_questions.
• GET /surveys/{survey_id}/questions → client fetch list.
• Each survey linked to a session_id (UUIDv7) for later analytics.

3.4 Chat Completions
• POST /chat/completions accepts {session_id, messages[]}; streams OpenAI completion tokens back.
• All prompts, deltas, and final text persisted.

3.5 CRM-Style Admin Endpoints
• /admin/users, /admin/surveys, /admin/logs, /admin/invoices – full CRUD with pagination & filtering.

3.6 Streamlit Proof-of-Concept UI
• Container web-ui connects to FastAPI only (no direct OpenAI/DB access).
• Pages: Authentication, Create Survey, Take Survey, Chat Playground, Billing Dashboard.

⸻

4. Non-Functional Requirements
• Performance: P99 API response < 250 ms (not counting external LLM latency).
• Scalability: Horizontal scaling of FastAPI pods behind load-balancer; DB vertical scaling via managed Postgres possible.
• Security: HTTPS (handled upstream), CORS & CSRF, rate-limiting (slowapi). Comply with OWASP Top 10.
• Observability: Structured JSON logs (uvicorn log-config) + database event log table. OpenTelemetry traces optional.
• Reliability: Graceful shutdowns, health-check endpoints (/health/live, /health/ready).

⸻

5. Technical Architecture

┌─────────────┐ ┌───────────────┐ ┌──────────────┐
│ Streamlit │──► │ FastAPI (+uv) │ ───►│ PostgreSQL │
│ (web-ui) │ │ openai,auth │ │ 13-alpine │
└─────────────┘ └───────────────┘ └──────────────┘
▲ ▲ docker‐network ▲
│ │ volumes
└────────────────┴────────────────────────────────┘

• uv Pocket Manager manages virtual-env within api container.
• Docker Compose service names: api, db, web-ui.
• Shared .env file mounted into all containers.
• Helm chart generated via scripts/helmize.sh (wrapper around Kompose or bespoke template generator).

⸻

6. Data Model (SQLAlchemy ORM)

Table Fields (non-exhaustive)
users id (UUID PK), email (unique), hashed_pw, role, created_at
oauth_accounts id, user_id FK, provider, provider_uid, access_token, refresh_token, expires_at
subscriptions id, user_id FK, tier enum, status enum, current_period_end
invoices id, subscription_id FK, amount_cents, currency, status, external_ref
surveys id, user_id FK, meta_prompt, created_at, status
survey_questions id, survey_id FK, ordinal, question_text, question_type
survey_responses id, survey_id FK, respondent_uid, answers (JSONB), submitted_at
chat_sessions id (session_id), user_id FK, survey_id nullable
chat_messages id, session_id FK, role, content, token_count, created_at
event_logs id, event_type, payload (JSONB), occurred_at

All tables stamped via Alembic migrations.

⸻

7. API Surface (excerpt)

Method & Path Purpose Auth Throttling
POST /users/ Create account none IP rate-limit
DELETE /users/{id} Delete self JWT strict
GET /oauth/{provider}/login Redirect none normal
POST /surveys/meta-prompt Store raw user prompt JWT plan quotas
POST /surveys/{meta_id}/questions Generate questions JWT LLM quota
POST /chat/completions Chat with AI JWT streaming, tiered
GET /admin/logs Paginated event logs Admin JWT high

Return bodies follow RFC 7807 error format for non-2xx.

⸻

8. Configuration & Deployment

8.1 Environment Variables

POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=survey_app
OPENAI_API_KEY=
JWT_SECRET=
OAUTH_GOOGLE_CLIENT_ID=
... (other providers)

8.2 Docker Compose (overview)

services:
db:
image: postgres:13-alpine
env_file: .env
volumes: ["pgdata:/var/lib/postgresql/data"]
api:
build: ./api
command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
depends_on: [db]
env_file: .env
web-ui:
build: ./web-ui
command: streamlit run ui.py --server.port 8501
depends_on: [api]
env_file: .env
volumes:
pgdata:

8.3 Helm Conversion Script (scripts/helmize.sh)
• Validate docker-compose.yml exists.
• Run kompose convert -o charts/.
• Inject Helm values.yaml for image tags, env secrets, resource limits.

⸻

9. CI / CD
• Pre-commit hooks: ruff, mypy, black.
• GitHub Actions:
• test.yml – unit + integration tests inside Docker.
• build.yml – build & push multi-arch images.
• deploy.yml – optional Helm upgrade to staging.
• Minimum test coverage: 90 % lines, enforced.

⸻

10. Edge-Case & Error-Handling Matrix

Scenario Expected Behaviour
Duplicate email sign-up 409 Conflict JSON Problem Detail
Payment processor retries webhook Idempotent invoice update; no duplicate rows
OpenAI 5xx or timeout Retry exponential ≤ 3, else 503 returned to caller
DB unreachable FastAPI returns 503, health-check fails readiness probe
User deletes account mid-chat Graceful termination; orphaned session cleaned nightly


⸻

11. Acceptance Criteria (MVP)
1. docker compose up results in three healthy containers (api, db, web-ui).
2. Users can register via Google OAuth and create at least one survey.
3. Survey question generation returns ≥ 5 questions and persists to DB.
4. Chat completion endpoint streams tokens and logs all messages.
5. Billing simulation endpoint creates invoices stored in DB and reflected in /admin/invoices.
6. Helm chart installs to local K8s (kind) with successful health probes.
7. Unit + integration tests pass (pytest -q) with coverage ≥ 90 %.

⸻

12. Future Enhancements (Beyond MVP)
• Stripe or Paddle live payment integration.
• Real-time WebSocket pushes for chat.
• RBAC & organisation accounts.
• Analytics dashboard (superset / metabase).
• Internationalisation / localisation.

⸻

Last updated: 2025-05-16
