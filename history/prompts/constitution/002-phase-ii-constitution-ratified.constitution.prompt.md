---
id: 002
title: Phase II Constitution Ratified
stage: constitution
date: 2026-01-14
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: 001-json-persistence
user: Waqar Ali
command: /sp.constitution
labels: ["constitution", "phase-2", "full-stack", "governance", "security", "jwt", "better-auth"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - CLAUDE.md
tests:
  - null
---

## Prompt

/sp.constitution

Project: Todo Full-Stack Web Application (Phase II)

Overview:
Transform an in-memory console todo app into a secure, multi-user,
full-stack web application with persistent storage and authentication,
built entirely using a spec-driven, agentic workflow.

This phase is divided into 3 independent but composable specs:
1. Core Backend & Data Persistence
2. Frontend Web Application
3. Authentication & API Security

--------------------------------------------------

Core Principles:
- Spec-first, agent-driven development only
- No manual coding at any stage
- Clear separation of frontend, backend, and auth concerns
- Stateless backend with secure user isolation
- Deterministic business logic; auth is enforcement, not logic
- Production-minded security, even at basic level

--------------------------------------------------

Key Standards:
- Every spec must be independently reviewable
- All API behavior defined before implementation
- Frontend communicates with backend only via REST APIs
- Authentication enforced at API boundary
- All data access strictly scoped to authenticated user
- Environment-based configuration (no hardcoded secrets)

--------------------------------------------------

Technology Constraints:
- Frontend: Next.js 16+ (App Router)
- Backend: FastAPI (Python)
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Workflow: Claude Code + Spec-Kit Plus

--------------------------------------------------

Security Standards:
- All API endpoints require valid JWT
- JWT verified on backend using shared secret
- User identity derived only from verified token
- Task ownership enforced on every operation
- Unauthorized access returns 401
- Cross-user data access is strictly forbidden

--------------------------------------------------

Non-Goals:
- Role-based access control (RBAC)
- Social login providers
- Advanced task features (tags, priorities, reminders)
- Background jobs or real-time updates
- Performance optimization beyond correctness

--------------------------------------------------

Success Criteria:
- All 5 basic todo features available via web UI
- REST API fully secured with JWT authentication
- Each user sees and modifies only their own tasks
- Data persists across restarts using Neon DB
- All three specs integrate cleanly without overlap
- Entire phase is traceable, spec-driven, and reviewable

## Response snapshot

Created and ratified **Todo Full-Stack Web Application Constitution v2.0.0** for Phase II development.

**Version Change:** 1.0.0 → 2.0.0 (MAJOR bump due to complete scope change)

**Key deliverables:**

1. **6 Core Principles established:**
   - I. Spec-First, Agent-Driven Development (mandatory workflow)
   - II. Agentic Dev Stack Workflow (Spec → Plan → Tasks → Implement)
   - III. Separation of Concerns (frontend/backend/auth boundaries)
   - IV. Stateless Backend with User Isolation (JWT-based identity)
   - V. Deterministic Business Logic (auth is enforcement, not logic)
   - VI. Production-Minded Security (first-class concern)

2. **Technology Stack defined:**
   - Frontend: Next.js 16+ (App Router)
   - Backend: Python FastAPI
   - ORM: SQLModel
   - Database: Neon Serverless PostgreSQL
   - Authentication: Better Auth (JWT tokens)

3. **Security Standards specified:**
   - JWT verification on backend using shared secret
   - User ID matching between token and URL parameters
   - HTTP 401 for unauthorized, HTTP 403 for cross-user access attempts

4. **Three Independent Specs structure:**
   - Core Backend & Data Persistence
   - Frontend Web Application
   - Authentication & API Security

5. **Templates validated:** All three templates (plan, spec, tasks) are compatible with new constitution.

6. **Sync Impact Report:** Embedded as HTML comment at top of constitution file.

## Outcome

- ✅ Impact: Constitution v2.0.0 ratified as source of truth for Phase II development
- 🧪 Tests: N/A (governance document, not code)
- 📁 Files: 2 files modified (.specify/memory/constitution.md, CLAUDE.md updated earlier)
- 🔁 Next prompts: Create 3 independent specs using /sp.specify for Backend, Frontend, and Auth
- 🧠 Reflection: Successfully transformed comprehensive user requirements into structured constitution with clear principles, security standards, and success criteria. MAJOR version bump justified by complete scope change from CLI to full-stack web app.

## Evaluation notes (flywheel)

- Failure modes observed: None - user input was comprehensive with clear structure
- Graders run and results (PASS/FAIL): Manual validation PASS (all placeholders filled, no unresolved tokens, dates ISO format, principles declarative and testable)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
