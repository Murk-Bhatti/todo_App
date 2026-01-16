# Tasks: Frontend Web Application

**Input**: Design documents from `/specs/003-frontend-web-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/api-types.ts, research.md, quickstart.md

**Tests**: Tests are NOT explicitly requested in the spec. Test tasks are omitted per task generation rules.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `src/frontend/` for Next.js frontend
- Paths shown below follow plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create frontend project directory structure at src/frontend/ with subdirectories: app/, components/, lib/
- [ ] T002 Initialize Next.js 16+ project with TypeScript in src/frontend/package.json
- [ ] T003 [P] Create .env.example with NEXT_PUBLIC_API_URL and BETTER_AUTH_SECRET placeholders at src/frontend/.env.example
- [ ] T004 [P] Configure Tailwind CSS with tailwind.config.ts at src/frontend/tailwind.config.ts
- [ ] T005 [P] Configure TypeScript with strict mode at src/frontend/tsconfig.json
- [ ] T006 [P] Create next.config.ts with API rewrites at src/frontend/next.config.ts

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T007 Create API types from contract at src/frontend/lib/api/types.ts (Task, TaskCreate, TaskUpdate, TaskListResponse, ApiError)
- [ ] T008 Create API client with fetch wrapper and JWT header injection at src/frontend/lib/api/client.ts
- [ ] T009 [P] Configure Better Auth for Next.js at src/frontend/lib/auth/config.ts
- [ ] T010 [P] Create auth middleware for route protection at src/frontend/middleware.ts
- [ ] T011 [P] Create Tailwind utility function (cn) at src/frontend/lib/utils/cn.ts
- [ ] T012 Create root layout with Better Auth provider at src/frontend/app/layout.tsx
- [ ] T013 [P] Create global CSS with Tailwind imports at src/frontend/app/globals.css
- [ ] T014 [P] Create Button component with loading state at src/frontend/components/ui/Button.tsx
- [ ] T015 [P] Create Input component with validation styling at src/frontend/components/ui/Input.tsx
- [ ] T016 [P] Create Card component for task display at src/frontend/components/ui/Card.tsx
- [ ] T017 [P] Create Spinner component for loading states at src/frontend/components/ui/Spinner.tsx
- [ ] T018 [P] Create Toast component for notifications at src/frontend/components/ui/Toast.tsx
- [ ] T019 Create useToast hook for notification management at src/frontend/lib/hooks/useToast.ts
- [ ] T020 Create global error boundary at src/frontend/app/error.tsx

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel ✓

---

## Phase 3: User Story 6 - Authentication Flow (Priority: P1) 🎯 MVP

**Goal**: Allow users to sign in and sign out securely to access their personal tasks

**Independent Test**: Complete login flow, verify access to protected pages, logout and verify redirection

### Implementation for User Story 6

- [ ] T021 [US6] Create auth layout (minimal, no nav) at src/frontend/app/(auth)/layout.tsx
- [ ] T022 [US6] Create login page component at src/frontend/app/(auth)/login/page.tsx
- [ ] T023 [US6] Implement login form with email/password fields and validation at src/frontend/app/(auth)/login/page.tsx
- [ ] T024 [US6] Add login error handling (invalid credentials, network errors) at src/frontend/app/(auth)/login/page.tsx
- [ ] T025 [US6] Implement redirect to task page on successful login at src/frontend/app/(auth)/login/page.tsx
- [ ] T026 [US6] Create protected app layout with header at src/frontend/app/(app)/layout.tsx
- [ ] T027 [US6] Create Header component with user info and logout button at src/frontend/components/Header.tsx
- [ ] T028 [US6] Implement logout functionality clearing session and redirecting at src/frontend/components/Header.tsx

**Checkpoint**: At this point, User Story 6 should be fully functional - users can login/logout ✓

---

## Phase 4: User Story 1 - View My Task List (Priority: P1) 🎯 MVP

**Goal**: Display all tasks belonging to the authenticated user on the main page

**Independent Test**: Login and verify task list displays correctly, shows loading state, handles empty state

### Implementation for User Story 1

- [ ] T029 [US1] Create useTasks hook with fetch functionality at src/frontend/lib/hooks/useTasks.ts
- [ ] T030 [US1] Implement loading state in useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T031 [US1] Implement error state in useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T032 [US1] Create EmptyState component for no tasks message at src/frontend/components/EmptyState.tsx
- [ ] T033 [US1] Create ErrorState component with retry button at src/frontend/components/ErrorState.tsx
- [ ] T034 [US1] Create TaskCard component displaying title, description, completion status at src/frontend/components/TaskCard.tsx
- [ ] T035 [US1] Create TaskList component mapping tasks to TaskCards at src/frontend/components/TaskList.tsx
- [ ] T036 [US1] Add loading spinner display in TaskList at src/frontend/components/TaskList.tsx
- [ ] T037 [US1] Add empty state display in TaskList at src/frontend/components/TaskList.tsx
- [ ] T038 [US1] Add error state display in TaskList at src/frontend/components/TaskList.tsx
- [ ] T039 [US1] Create main task page integrating TaskList at src/frontend/app/(app)/page.tsx
- [ ] T040 [US1] Add responsive styling for desktop/tablet/mobile in TaskList at src/frontend/components/TaskList.tsx

**Checkpoint**: At this point, User Stories 6 AND 1 should both work - users can login and view tasks ✓

---

## Phase 5: User Story 2 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to create new tasks using a simple form

**Independent Test**: Fill out task creation form, submit, verify new task appears in list

### Implementation for User Story 2

- [ ] T041 [US2] Create Zod validation schema for task creation at src/frontend/lib/api/types.ts
- [ ] T042 [US2] Create TaskForm component with title and description fields at src/frontend/components/TaskForm.tsx
- [ ] T043 [US2] Add React Hook Form integration with Zod validation at src/frontend/components/TaskForm.tsx
- [ ] T044 [US2] Add character count display for title (200 max) and description (2000 max) at src/frontend/components/TaskForm.tsx
- [ ] T045 [US2] Add loading state to submit button preventing double submission at src/frontend/components/TaskForm.tsx
- [ ] T046 [US2] Add createTask method to useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T047 [US2] Implement optimistic update adding task to list at src/frontend/lib/hooks/useTasks.ts
- [ ] T048 [US2] Add error handling with toast notification on create failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T049 [US2] Integrate TaskForm into main page at src/frontend/app/(app)/page.tsx
- [ ] T050 [US2] Clear form after successful submission at src/frontend/components/TaskForm.tsx

**Checkpoint**: At this point, User Stories 6, 1, AND 2 should all work - users can view and create tasks ✓

---

## Phase 6: User Story 3 - Mark Task as Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle task completion status with a single click

**Independent Test**: Click checkbox/toggle on task, verify visual state changes and persists after refresh

### Implementation for User Story 3

- [ ] T051 [US3] Add toggleTask method to useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T052 [US3] Implement optimistic toggle with revert on failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T053 [US3] Add checkbox/toggle UI to TaskCard component at src/frontend/components/TaskCard.tsx
- [ ] T054 [US3] Add visual styling for completed tasks (strikethrough, muted colors) at src/frontend/components/TaskCard.tsx
- [ ] T055 [US3] Add error toast notification on toggle failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T056 [US3] Wire toggle handler from TaskList to TaskCard at src/frontend/components/TaskList.tsx

**Checkpoint**: At this point, User Stories 6, 1, 2, AND 3 should all work - users can view, create, and toggle tasks ✓

---

## Phase 7: User Story 4 - Edit an Existing Task (Priority: P2)

**Goal**: Allow users to edit task title and description

**Independent Test**: Click edit on task, modify content, save, verify changes persist

### Implementation for User Story 4

- [ ] T057 [US4] Add updateTask method to useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T058 [US4] Implement optimistic update with revert on failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T059 [US4] Add edit mode state to TaskCard component at src/frontend/components/TaskCard.tsx
- [ ] T060 [US4] Add edit button to TaskCard triggering edit mode at src/frontend/components/TaskCard.tsx
- [ ] T061 [US4] Modify TaskForm to support edit mode with initial data at src/frontend/components/TaskForm.tsx
- [ ] T062 [US4] Add cancel button to TaskForm closing edit mode without saving at src/frontend/components/TaskForm.tsx
- [ ] T063 [US4] Integrate inline TaskForm in TaskCard for edit mode at src/frontend/components/TaskCard.tsx
- [ ] T064 [US4] Add error handling preserving edits on save failure at src/frontend/components/TaskForm.tsx
- [ ] T065 [US4] Wire update handler through TaskList to TaskCard at src/frontend/components/TaskList.tsx

**Checkpoint**: At this point, User Stories 6, 1, 2, 3, AND 4 should all work - full task management except delete ✓

---

## Phase 8: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Allow users to permanently delete tasks with confirmation

**Independent Test**: Click delete on task, confirm, verify task is removed from list

### Implementation for User Story 5

- [ ] T066 [US5] Add deleteTask method to useTasks hook at src/frontend/lib/hooks/useTasks.ts
- [ ] T067 [US5] Implement optimistic delete with revert on failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T068 [US5] Add delete button to TaskCard component at src/frontend/components/TaskCard.tsx
- [ ] T069 [US5] Create confirmation dialog/modal for delete action at src/frontend/components/TaskCard.tsx
- [ ] T070 [US5] Add error toast notification on delete failure at src/frontend/lib/hooks/useTasks.ts
- [ ] T071 [US5] Wire delete handler through TaskList to TaskCard at src/frontend/components/TaskList.tsx

**Checkpoint**: All 6 user stories should now be independently functional ✓

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T072 [P] Add responsive breakpoint testing at all screen sizes (320px to 2560px) in all components
- [ ] T073 [P] Add button debouncing/disabling during API operations at src/frontend/components/TaskCard.tsx
- [ ] T074 [P] Ensure all API calls include JWT via client at src/frontend/lib/api/client.ts
- [ ] T075 [P] Add session expiry handling redirecting to login at src/frontend/lib/api/client.ts
- [ ] T076 Run quickstart.md validation checklist at specs/003-frontend-web-app/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **Auth (Phase 3)**: Depends on Foundational - BLOCKS all other user stories
- **User Stories (Phase 4-8)**: All depend on Auth phase completion
  - US1 View Tasks can proceed first (needs TaskCard, TaskList)
  - US2 Add Task depends on US1 (uses TaskForm with same list)
  - US3 Toggle, US4 Edit, US5 Delete can proceed after US2 (all modify existing tasks)
- **Polish (Phase 9)**: Depends on all user stories being complete

### User Story Dependencies

```
Phase 1: Setup
    │
    ▼
Phase 2: Foundational (BLOCKS ALL)
    │
    ▼
Phase 3: US6 Authentication (P1) ──► BLOCKS ALL TASK STORIES
    │
    ▼
Phase 4: US1 View Tasks (P1) ──► Phase 5: US2 Add Task (P1)
                                        │
                                        ▼
                             ┌──────────┼──────────┐
                             │          │          │
                             ▼          ▼          ▼
                      Phase 6:    Phase 7:    Phase 8:
                      US3 Toggle  US4 Edit    US5 Delete
                        (P2)        (P2)        (P3)
                             │          │          │
                             └──────────┼──────────┘
                                        │
                                        ▼
                               Phase 9: Polish
```

### Within Each User Story

- Types/schemas before components
- Hooks before UI components
- UI components before page integration
- Base functionality before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003, T004, T005, T006)
- All Foundational UI components marked [P] can run in parallel (T014-T018)
- Once Auth phase completes, view/add task stories can proceed
- Once Add Task is complete, Toggle/Edit/Delete can proceed in parallel (T051-T071)
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch all UI components in parallel:
Task: "Create Button component at src/frontend/components/ui/Button.tsx"
Task: "Create Input component at src/frontend/components/ui/Input.tsx"
Task: "Create Card component at src/frontend/components/ui/Card.tsx"
Task: "Create Spinner component at src/frontend/components/ui/Spinner.tsx"
Task: "Create Toast component at src/frontend/components/ui/Toast.tsx"
```

---

## Implementation Strategy

### MVP First (Auth + View + Add Tasks)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: Authentication (US6)
4. Complete Phase 4: View Tasks (US1)
5. Complete Phase 5: Add Tasks (US2)
6. **STOP and VALIDATE**: Test login → view → create flow
7. Deploy/demo if ready - this is a functional MVP!

### Incremental Delivery

1. Setup + Foundational + Auth → Users can login/logout
2. Add US1 (View) → Users see task list → Test independently
3. Add US2 (Create) → Users create tasks → **MVP Complete!**
4. Add US3 (Toggle) → Users mark complete → Test independently
5. Add US4 (Edit) → Users modify tasks → Test independently
6. Add US5 (Delete) → Users remove tasks → **Full Feature Complete!**
7. Each story adds value without breaking previous stories

---

## Task Summary

| Phase | Story | Task Count | Key File | Priority |
|-------|-------|------------|----------|----------|
| 1 | Setup | 6 | src/frontend/ | - |
| 2 | Foundational | 14 | src/frontend/lib/, components/ui/ | - |
| 3 | US6 Auth | 8 | src/frontend/app/(auth)/ | P1 |
| 4 | US1 View | 12 | src/frontend/components/TaskList.tsx | P1 |
| 5 | US2 Add | 10 | src/frontend/components/TaskForm.tsx | P1 |
| 6 | US3 Toggle | 6 | src/frontend/components/TaskCard.tsx | P2 |
| 7 | US4 Edit | 9 | src/frontend/components/TaskCard.tsx | P2 |
| 8 | US5 Delete | 6 | src/frontend/components/TaskCard.tsx | P3 |
| 9 | Polish | 5 | cross-cutting | - |
| **Total** | | **76** | | |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
