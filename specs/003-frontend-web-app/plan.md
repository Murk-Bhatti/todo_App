# Implementation Plan: Frontend Web Application

**Branch**: `003-frontend-web-app` | **Date**: 2026-01-16 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-frontend-web-app/spec.md`

## Summary

Implement a responsive Next.js 16+ frontend application for the Todo Full-Stack Web Application. The frontend allows authenticated users to manage their todo tasks (create, view, edit, toggle, delete) by consuming REST APIs from the FastAPI backend. Uses Better Auth for authentication, Tailwind CSS for styling, and React Hook Form with Zod for form validation.

## Technical Context

**Language/Version**: TypeScript 5+, React 19+, Next.js 16+
**Primary Dependencies**: Next.js (App Router), Better Auth, Tailwind CSS, React Hook Form, Zod
**Storage**: N/A (frontend-only; backend handles persistence)
**Testing**: Jest + React Testing Library (optional for MVP)
**Target Platform**: Modern browsers (Chrome, Firefox, Safari, Edge - latest 2 versions)
**Project Type**: Web application (frontend portion)
**Performance Goals**: <100ms loading state appearance; <1s error message display
**Constraints**: Mobile-first responsive (320px to 2560px); all API calls include JWT
**Scale/Scope**: MVP hackathon scope; ~10 components, 3 pages

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-First, Agent-Driven Development | ✅ PASS | Spec created via `/sp.specify` before this plan |
| II. Agentic Dev Stack Workflow | ✅ PASS | Following Spec → Plan → Tasks → Implement |
| III. Separation of Concerns | ✅ PASS | Frontend-only; no backend logic |
| IV. Stateless Backend with User Isolation | ✅ PASS | JWT auth; user_id in all API paths |
| V. Deterministic Business Logic | ✅ PASS | UI reflects API state consistently |
| VI. Production-Minded Security | ✅ PASS | JWT in httpOnly cookies; secure transmission |

**Technology Constraints Compliance**:
- ✅ Frontend: Next.js 16+ App Router
- ✅ Styling: Tailwind CSS
- ✅ Authentication: Better Auth (JWT)
- ✅ API: REST consumption only (no direct DB access)

## Project Structure

### Documentation (this feature)

```text
specs/003-frontend-web-app/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0: Research decisions
├── data-model.md        # Phase 1: Frontend types
├── quickstart.md        # Phase 1: Developer guide
├── contracts/
│   └── api-types.ts     # Phase 1: TypeScript API types
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks)
```

### Source Code (repository root)

```text
src/frontend/
├── app/                    # Next.js App Router
│   ├── (auth)/             # Public auth pages (route group)
│   │   ├── login/
│   │   │   └── page.tsx    # Login page
│   │   └── layout.tsx      # Auth layout (minimal)
│   ├── (app)/              # Protected app pages (route group)
│   │   ├── layout.tsx      # Main layout with header
│   │   └── page.tsx        # Task list page (main)
│   ├── layout.tsx          # Root layout
│   ├── globals.css         # Global styles + Tailwind
│   └── error.tsx           # Global error boundary
├── components/
│   ├── ui/                 # Base UI components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Card.tsx
│   │   ├── Spinner.tsx
│   │   └── Toast.tsx
│   ├── TaskCard.tsx        # Single task display
│   ├── TaskForm.tsx        # Create/edit task form
│   ├── TaskList.tsx        # Task list with states
│   ├── EmptyState.tsx      # No tasks message
│   ├── ErrorState.tsx      # Error with retry
│   └── Header.tsx          # App header with logout
├── lib/
│   ├── api/
│   │   ├── client.ts       # Fetch wrapper with auth
│   │   └── types.ts        # API types (from contracts)
│   ├── auth/
│   │   └── config.ts       # Better Auth configuration
│   ├── hooks/
│   │   ├── useTasks.ts     # Task CRUD operations hook
│   │   └── useToast.ts     # Toast notification hook
│   └── utils/
│       └── cn.ts           # Tailwind class merge utility
├── middleware.ts           # Auth route protection
├── .env.example
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── next.config.ts
```

**Structure Decision**: Using `src/frontend/` structure to complement existing `src/backend/` from spec 002. This is a web application with separate frontend/backend codebases.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Next.js App Router                        │
├─────────────────────────────────────────────────────────────┤
│ Pages                                                        │
│ ├── (auth)/login    → LoginForm component                   │
│ └── (app)/          → TaskList + TaskForm components        │
├─────────────────────────────────────────────────────────────┤
│ Components                                                   │
│ ├── TaskList        → Maps tasks to TaskCard                │
│ ├── TaskCard        → Display + actions (toggle/edit/delete)│
│ ├── TaskForm        → Create/edit with validation           │
│ └── Header          → User info + logout                    │
├─────────────────────────────────────────────────────────────┤
│ Hooks & Services                                             │
│ ├── useTasks()      → State + CRUD operations               │
│ ├── useAuth()       → Better Auth session (built-in)        │
│ └── api client      → Fetch + JWT headers                   │
├─────────────────────────────────────────────────────────────┤
│ Auth Layer                                                   │
│ ├── middleware.ts   → Route protection                      │
│ └── Better Auth     → Session management                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│              Backend API (spec 002-backend-api)              │
│ GET/POST/PUT/PATCH/DELETE /api/users/{userId}/todos[/{id}]  │
└─────────────────────────────────────────────────────────────┘
```

## Key Design Decisions

| Decision | Choice | Reference |
|----------|--------|-----------|
| Routing | App Router with route groups | [research.md](./research.md#decision-1) |
| State Management | React hooks + context | [research.md](./research.md#decision-2) |
| Data Fetching | Client Components | [research.md](./research.md#decision-3) |
| Error Handling | Local + toast + boundary | [research.md](./research.md#decision-4) |
| Auth Integration | Better Auth Next.js | [research.md](./research.md#decision-5) |
| API Client | Typed fetch wrapper | [research.md](./research.md#decision-6) |
| Styling | Tailwind CSS | [research.md](./research.md#decision-7) |
| Forms | React Hook Form + Zod | [research.md](./research.md#decision-8) |

## Component Hierarchy

```
RootLayout
├── AuthLayout (public)
│   └── LoginPage
│       └── LoginForm
└── AppLayout (protected)
    ├── Header
    │   └── LogoutButton
    └── TaskPage
        ├── TaskForm (create mode)
        ├── TaskList
        │   ├── Spinner (loading)
        │   ├── EmptyState (no tasks)
        │   ├── ErrorState (fetch error)
        │   └── TaskCard[] (tasks)
        │       ├── Checkbox (toggle)
        │       ├── TaskContent
        │       ├── EditButton
        │       └── DeleteButton
        └── TaskForm (edit mode, modal/inline)
```

## API Integration Summary

| UI Action | Hook Method | API Call | Response |
|-----------|-------------|----------|----------|
| Load tasks | `useTasks.fetch()` | GET `/users/{id}/todos` | TaskListResponse |
| Create task | `useTasks.create()` | POST `/users/{id}/todos` | Task |
| Edit task | `useTasks.update()` | PUT `/users/{id}/todos/{taskId}` | Task |
| Toggle task | `useTasks.toggle()` | PATCH `/users/{id}/todos/{taskId}` | Task |
| Delete task | `useTasks.delete()` | DELETE `/users/{id}/todos/{taskId}` | 204 |

## Testing Strategy

### UI Validation

1. **Manual Testing** (MVP):
   - All 5 task operations work correctly
   - Loading states appear immediately
   - Error states show retry option
   - Empty state displays when no tasks
   - Responsive layout at all breakpoints

2. **Auth Testing**:
   - Unauthenticated access redirects to login
   - Login/logout flows complete correctly
   - Token expiry handled gracefully

3. **API Contract Testing**:
   - JWT attached to all authenticated requests
   - Correct HTTP methods used
   - Request/response shapes match contract

## Dependencies on Other Specs

| Spec | Dependency | Status |
|------|------------|--------|
| 002-backend-api | REST API endpoints | ✅ Complete |
| Auth spec (TBD) | Better Auth tokens | Assumed compatible |

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Better Auth config complexity | Auth not working | Follow official Next.js integration guide |
| CORS issues | API calls blocked | Ensure backend CORS configured |
| Token refresh edge cases | User logged out unexpectedly | Handle 401 globally, redirect to login |
| Tailwind CSS conflicts | Style inconsistencies | Use CSS layers, consistent utility classes |

## Complexity Tracking

> No violations detected. Design follows simplicity principle.

| Item | Status |
|------|--------|
| No external state library | ✅ Simple |
| No SSR complexity | ✅ Client Components |
| Minimal dependencies | ✅ 5 key deps only |
| Standard patterns | ✅ Next.js conventions |

## Next Steps

1. Run `/sp.tasks` to generate actionable task breakdown
2. Implement tasks via `/sp.implement`
3. Validate against quickstart.md checklist
4. Integration test with backend API

---

**Plan Status**: ✅ Complete
**Ready for**: `/sp.tasks`
