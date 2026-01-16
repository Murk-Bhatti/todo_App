# Research: Frontend Web Application

**Feature Branch**: `003-frontend-web-app`
**Date**: 2026-01-16
**Status**: Complete

## Overview

This document captures research decisions for the Frontend Web Application feature. All technical unknowns have been resolved to enable Phase 1 design.

---

## Decision 1: Routing Strategy (App Router)

**Context**: Next.js 16+ App Router provides layouts and nested routing. Need to decide on page organization.

**Decision**: Use App Router with route groups for clean organization

**Rationale**:
- Route groups `(auth)` and `(app)` separate public/protected pages without affecting URLs
- Shared layouts enable consistent UI (header, navigation) across protected pages
- Middleware-based auth checks at the route group level
- File-based routing is more intuitive than manual route configuration

**Alternatives Considered**:
- Pages Router (legacy): Rejected - App Router is the recommended approach for new projects
- Flat page structure: Rejected - harder to share layouts and manage auth boundaries

**Implementation**:
```
src/frontend/app/
├── (auth)/              # Public auth pages
│   ├── login/
│   └── layout.tsx       # Minimal layout (no nav)
├── (app)/               # Protected app pages
│   ├── layout.tsx       # Main layout with header
│   └── page.tsx         # Task list page (main)
└── layout.tsx           # Root layout
```

---

## Decision 2: State Management Approach

**Context**: Need to manage task list state, loading states, and user session across components.

**Decision**: Use React hooks with local component state + context for auth

**Rationale**:
- Task state is localized to the main page and its children
- No complex cross-page state sharing required
- Auth state uses Better Auth's built-in context/hooks
- Simpler than Redux/Zustand for this scale
- Custom hooks abstract data fetching logic

**Alternatives Considered**:
- Redux: Rejected - overkill for single-page task list
- Zustand: Rejected - additional dependency not justified
- React Query/SWR: Considered but rejected - adds complexity; native fetch + useEffect sufficient for MVP

**Implementation**:
```typescript
// Custom hook for task operations
function useTasks(userId: string) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);
  // ... fetch, create, update, delete, toggle methods
}
```

---

## Decision 3: Data Fetching Strategy

**Context**: Need to fetch tasks from backend API. App Router supports Server Components and Client Components.

**Decision**: Use Client Components with client-side fetching for all task operations

**Rationale**:
- All task operations require authentication (JWT token)
- JWT tokens are best handled client-side for security
- Optimistic updates require client-side state management
- Server Components would need to forward auth headers, adding complexity
- Consistent pattern: all interactive features are Client Components

**Alternatives Considered**:
- Server Components with server-side fetch: Rejected - complicates auth token handling
- Mixed approach: Rejected - inconsistent patterns, harder to maintain

**Implementation**:
```typescript
// All task pages are Client Components
"use client"

export default function TaskPage() {
  const { user, token } = useAuth();
  const { tasks, loading, error, ... } = useTasks(user.id);
  // ...
}
```

---

## Decision 4: Error Handling Strategy

**Context**: Need to handle API errors (401, 403, 404, 500) and network failures consistently.

**Decision**: Local error handling with toast notifications + global error boundary for crashes

**Rationale**:
- Most errors are operation-specific (e.g., "Failed to create task")
- Local handling allows retry without page refresh
- Toast notifications provide non-intrusive feedback
- Global error boundary catches unexpected React crashes
- Consistent error format from backend simplifies parsing

**Alternatives Considered**:
- Global error state only: Rejected - loses context of which operation failed
- No error boundary: Rejected - crashes would show white screen

**Implementation**:
```typescript
// Local error handling in hooks
try {
  const response = await api.createTask(data);
  setTasks([response, ...tasks]);
} catch (error) {
  showToast({ type: 'error', message: 'Failed to create task. Try again.' });
  throw error; // Allow component to handle if needed
}
```

---

## Decision 5: Authentication Integration

**Context**: Better Auth is specified for authentication. Need to integrate with Next.js App Router.

**Decision**: Use Better Auth's Next.js adapter with middleware protection

**Rationale**:
- Better Auth provides official Next.js integration
- Middleware protects routes at the edge (before page loads)
- Session stored in httpOnly cookie (secure by default)
- Provides hooks for client-side auth state
- JWT token accessible via Better Auth API for backend calls

**Alternatives Considered**:
- Custom auth implementation: Rejected - reinventing the wheel
- NextAuth.js: Rejected - spec requires Better Auth specifically

**Implementation**:
```typescript
// middleware.ts
export default auth((req) => {
  if (!req.auth && req.nextUrl.pathname.startsWith('/')) {
    return NextResponse.redirect(new URL('/login', req.url));
  }
});

// Protected pages use auth hook
const { user, session } = useAuth();
```

---

## Decision 6: API Client Structure

**Context**: Need to call backend API endpoints consistently with auth headers.

**Decision**: Create a typed API client module with fetch wrapper

**Rationale**:
- Centralized API configuration (base URL, headers)
- Type-safe request/response handling
- Consistent error handling
- Easy to mock for testing
- No additional dependencies (native fetch)

**Alternatives Considered**:
- Axios: Rejected - unnecessary dependency for simple REST calls
- tRPC: Rejected - backend is REST, not tRPC
- Raw fetch everywhere: Rejected - repetitive, error-prone

**Implementation**:
```typescript
// lib/api/client.ts
const api = {
  tasks: {
    list: (userId: string) => get<TaskListResponse>(`/users/${userId}/todos`),
    create: (userId: string, data: TaskCreate) => post<TaskResponse>(`/users/${userId}/todos`, data),
    update: (userId: string, taskId: string, data: TaskUpdate) => put<TaskResponse>(`/users/${userId}/todos/${taskId}`, data),
    toggle: (userId: string, taskId: string) => patch<TaskResponse>(`/users/${userId}/todos/${taskId}`),
    delete: (userId: string, taskId: string) => del(`/users/${userId}/todos/${taskId}`),
  }
};
```

---

## Decision 7: Styling Approach

**Context**: Need responsive CSS for desktop/tablet/mobile layouts.

**Decision**: Use Tailwind CSS with mobile-first responsive utilities

**Rationale**:
- Tailwind CSS is industry-standard for modern Next.js apps
- Mobile-first approach ensures responsive design
- Utility classes enable rapid UI development
- No CSS-in-JS runtime overhead
- Built-in responsive breakpoints match spec requirements (sm/md/lg)

**Alternatives Considered**:
- CSS Modules: Rejected - slower development velocity
- Styled Components: Rejected - runtime overhead, SSR complexity
- Plain CSS: Rejected - harder to maintain responsive styles

**Implementation**:
```tsx
// Mobile-first responsive design
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  {tasks.map(task => <TaskCard key={task.id} task={task} />)}
</div>
```

---

## Decision 8: Form Handling

**Context**: Need forms for task creation and editing with validation.

**Decision**: Use React Hook Form with Zod validation

**Rationale**:
- React Hook Form minimizes re-renders
- Zod provides type-safe schema validation
- Validation rules match backend (title required, max lengths)
- Better UX with real-time validation feedback
- Lightweight compared to alternatives

**Alternatives Considered**:
- Formik: Rejected - heavier, more boilerplate
- Native form handling: Rejected - manual validation is error-prone
- No validation library: Rejected - inconsistent validation

**Implementation**:
```typescript
const taskSchema = z.object({
  title: z.string().min(1, "Title is required").max(200),
  description: z.string().max(2000).optional(),
});

const { register, handleSubmit, formState: { errors } } = useForm({
  resolver: zodResolver(taskSchema),
});
```

---

## Summary of Technology Choices

| Area | Choice | Justification |
|------|--------|---------------|
| Routing | App Router with route groups | Clean auth/app separation |
| State | React hooks + auth context | Simple, sufficient for scope |
| Data Fetching | Client Components | Auth token handling |
| Error Handling | Local + toast + boundary | Granular control |
| Auth | Better Auth Next.js adapter | Per spec requirement |
| API Client | Typed fetch wrapper | Type-safe, no dependencies |
| Styling | Tailwind CSS | Rapid, responsive development |
| Forms | React Hook Form + Zod | Type-safe validation |

---

## Dependencies Summary

**Core**:
- next@16+ (App Router)
- react@19+
- typescript@5+

**Authentication**:
- better-auth (Next.js adapter)

**Styling**:
- tailwindcss@4+
- @tailwindcss/forms (form styling)

**Forms & Validation**:
- react-hook-form@7+
- zod@3+
- @hookform/resolvers (Zod integration)

**Development**:
- eslint + eslint-config-next
- prettier + prettier-plugin-tailwindcss
