# Tasks: Phase I – In-Memory Todo CLI

**Input**: Design documents from `/specs/phase-1/`
**Prerequisites**: plan.md ✅, spec.md ✅, data-model.md ✅, research.md ✅, quickstart.md ✅

**Tests**: Manual CLI execution only (no automated tests in Phase I per plan.md)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root (per plan.md)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create src/ directory structure per implementation plan
- [x] T002 [P] Create empty __init__.py in src/ directory

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Create Task dataclass in src/models.py with id, title, description, completed attributes
- [x] T004 Create TaskService class skeleton in src/services.py with _tasks dict and _next_id counter
- [x] T005 Create CLI parser skeleton in src/main.py with argparse subcommands structure

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add tasks with title and optional description

**Independent Test**: Run `python src/main.py add --title "Test"` and verify confirmation message with task ID

### Implementation for User Story 1

- [x] T006 [US1] Implement add_task() method in src/services.py (creates Task, assigns ID, stores in _tasks)
- [x] T007 [US1] Implement "add" subcommand in src/main.py with --title (required) and --description (optional) arguments
- [x] T008 [US1] Add title validation in src/services.py (reject empty/whitespace-only titles)
- [x] T009 [US1] Add confirmation message output in src/main.py after successful add

**Checkpoint**: User Story 1 complete - can add tasks and see confirmation

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Display all tasks with ID, title, and completion status

**Independent Test**: Add tasks, then run `python src/main.py list` and verify all tasks display correctly

### Implementation for User Story 2

- [x] T010 [US2] Implement get_all_tasks() method in src/services.py (returns list of all tasks)
- [x] T011 [US2] Implement "list" subcommand in src/main.py (no arguments required)
- [x] T012 [US2] Add formatted task display in src/main.py showing [ID] status title format
- [x] T013 [US2] Add empty list message handling in src/main.py ("No tasks found.")

**Checkpoint**: User Stories 1 AND 2 complete - core MVP functional (add + view)

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Toggle task completion status by ID

**Independent Test**: Add task, run `python src/main.py complete --id 1`, verify status changes, toggle again to verify it returns to incomplete

### Implementation for User Story 3

- [x] T014 [US3] Implement toggle_complete() method in src/services.py (finds task by ID, toggles completed flag)
- [x] T015 [US3] Implement "complete" subcommand in src/main.py with --id argument
- [x] T016 [US3] Add task-not-found error handling in src/services.py for toggle operation
- [x] T017 [US3] Add status change confirmation message in src/main.py

**Checkpoint**: User Story 3 complete - can track progress by marking tasks done

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Modify task title and/or description

**Independent Test**: Add task, run `python src/main.py update --id 1 --title "New"`, verify title changes

### Implementation for User Story 4

- [x] T018 [US4] Implement update_task() method in src/services.py (updates title and/or description, preserves other fields)
- [x] T019 [US4] Implement "update" subcommand in src/main.py with --id, --title, --description arguments
- [x] T020 [US4] Add empty title rejection in update operation in src/services.py
- [x] T021 [US4] Add task-not-found error handling in src/services.py for update operation
- [x] T022 [US4] Add success/error message output in src/main.py for update command

**Checkpoint**: User Story 4 complete - can refine tasks after creation

---

## Phase 7: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Remove task from the list by ID

**Independent Test**: Add task, run `python src/main.py delete --id 1`, verify task no longer appears in list

### Implementation for User Story 5

- [x] T023 [US5] Implement delete_task() method in src/services.py (removes task from _tasks dict)
- [x] T024 [US5] Implement "delete" subcommand in src/main.py with --id argument
- [x] T025 [US5] Add task-not-found error handling in src/services.py for delete operation
- [x] T026 [US5] Add success/error message output in src/main.py for delete command

**Checkpoint**: User Story 5 complete - can remove unwanted tasks

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and documentation

- [x] T027 Add help text to all CLI commands in src/main.py
- [x] T028 Verify all edge cases handled (invalid ID format, negative IDs, special characters)
- [x] T029 Run manual validation against all 10 test scenarios from plan.md
- [x] T030 Create README.md with project overview and usage instructions
- [x] T031 Copy constitution to constitution/phase-1.txt per required structure

**Checkpoint**: Phase I complete - all quality gates passed

---

## Dependencies & Execution Order

### Phase Dependencies

```text
Phase 1 (Setup)
    │
    ▼
Phase 2 (Foundational) ──── BLOCKS ALL USER STORIES
    │
    ├──► Phase 3 (US1: Add) ─────────┐
    │                                │
    ├──► Phase 4 (US2: View) ────────┼──► Can run in parallel after Phase 2
    │                                │
    ├──► Phase 5 (US3: Complete) ────┤
    │                                │
    ├──► Phase 6 (US4: Update) ──────┤
    │                                │
    └──► Phase 7 (US5: Delete) ──────┘
                                     │
                                     ▼
                              Phase 8 (Polish)
```

### User Story Dependencies

| Story | Depends On | Can Parallel With |
|-------|------------|-------------------|
| US1 (Add) | Phase 2 only | US2 (different command) |
| US2 (View) | Phase 2 only | US1 (different command) |
| US3 (Complete) | Phase 2 only | US4, US5 (different commands) |
| US4 (Update) | Phase 2 only | US3, US5 (different commands) |
| US5 (Delete) | Phase 2 only | US3, US4 (different commands) |

**Note**: US1 and US2 are both P1 priority but can be implemented in parallel since they touch different parts of the CLI and service layer.

### Within Each User Story

1. Service method implementation first
2. CLI subcommand implementation second
3. Error handling third
4. Output messages fourth

---

## Parallel Execution Examples

### Phase 2 (Foundational)

```bash
# These can run in sequence (same files):
T003 → T004 → T005
```

### User Stories (After Phase 2)

```bash
# US1 and US2 can start simultaneously:
Agent A: T006 → T007 → T008 → T009
Agent B: T010 → T011 → T012 → T013

# US3, US4, US5 can run in parallel:
Agent A: T014 → T015 → T016 → T017
Agent B: T018 → T019 → T020 → T021 → T022
Agent C: T023 → T024 → T025 → T026
```

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 1: Setup (T001-T002)
2. Complete Phase 2: Foundational (T003-T005)
3. Complete Phase 3: User Story 1 - Add (T006-T009)
4. Complete Phase 4: User Story 2 - View (T010-T013)
5. **STOP and VALIDATE**: Test add + list commands
6. Demo MVP if ready

### Incremental Delivery

1. Setup + Foundational → Structure ready
2. US1 (Add) → Can create tasks
3. US2 (View) → Can see tasks → **MVP Complete!**
4. US3 (Complete) → Can track progress
5. US4 (Update) → Can refine tasks
6. US5 (Delete) → Can remove tasks
7. Polish → Documentation and validation

### Single Developer Path

Execute tasks in order: T001 → T002 → ... → T031

---

## Task Summary

| Phase | Tasks | Parallel Opportunities |
|-------|-------|------------------------|
| Setup | 2 | T002 parallel with T001 |
| Foundational | 3 | None (sequential) |
| US1 (Add) | 4 | None within story |
| US2 (View) | 4 | Can parallel with US1 |
| US3 (Complete) | 4 | Can parallel with US4, US5 |
| US4 (Update) | 5 | Can parallel with US3, US5 |
| US5 (Delete) | 4 | Can parallel with US3, US4 |
| Polish | 5 | T027-T028 parallel, T030-T031 parallel |
| **Total** | **31** | **8+ parallel groups** |

---

## Notes

- No automated tests in Phase I (manual validation only)
- All tasks reference exact file paths
- Story labels [US1-US5] enable traceability to spec.md
- Each user story is independently testable
- Commit after each task or logical group
- Stop at any checkpoint to validate

---

**Tasks Version**: 1.0.0
**Author**: Claude Code
**Generated**: 2025-12-31
