# Tasks: JSON Persistence for Todo CLI

**Input**: Design documents from `/specs/001-json-persistence/`
**Prerequisites**: plan.md, spec.md, data-model.md, research.md, quickstart.md

**Tests**: Manual CLI execution only (no automated tests per plan.md)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root (per plan.md)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Add todo_data.json to .gitignore (data file should not be committed)

- [x] T001 Add todo_data.json to .gitignore file

**Checkpoint**: Project ready for persistence implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core serialization infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T002 Add to_dict() method to Task dataclass in src/models.py
- [x] T003 Add from_dict() classmethod to Task dataclass in src/models.py

**Checkpoint**: Task serialization ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Persist Tasks Across Sessions (Priority: P1)

**Goal**: Tasks survive across program restarts with their original IDs and status

**Independent Test**: Add a task, exit, restart, run `list` - task appears with same ID and status

### Implementation for User Story 1

- [x] T004 [US1] Add DATA_FILE path constant to src/services.py
- [x] T005 [US1] Implement _load() method in TaskService in src/services.py
- [x] T006 [US1] Implement _save() method in TaskService in src/services.py
- [x] T007 [US1] Modify TaskService.__init__() to call _load() on startup in src/services.py

**Checkpoint**: User Story 1 complete - tasks persist across restarts

---

## Phase 4: User Story 2 - Automatic Save on Every Change (Priority: P1)

**Goal**: Every mutation (add, update, delete, complete) saves immediately

**Independent Test**: Add a task, kill process abruptly, restart - task still exists

### Implementation for User Story 2

- [x] T008 [US2] Add _save() call to add_task() method in src/services.py
- [x] T009 [US2] Add _save() call to update_task() method in src/services.py
- [x] T010 [US2] Add _save() call to delete_task() method in src/services.py
- [x] T011 [US2] Add _save() call to toggle_complete() method in src/services.py

**Checkpoint**: User Story 2 complete - all changes saved immediately

---

## Phase 5: User Story 3 - Graceful First Run (Priority: P2)

**Goal**: Application works on first run without existing data file

**Independent Test**: Delete JSON file, run `list` - shows "No tasks found" without errors

### Implementation for User Story 3

- [x] T012 [US3] Handle FileNotFoundError in _load() - start with empty state in src/services.py
- [x] T013 [US3] Verify _save() creates file if not exists in src/services.py

**Checkpoint**: User Story 3 complete - first run works seamlessly

---

## Phase 6: User Story 4 - Preserve Task IDs (Priority: P2)

**Goal**: Task IDs remain stable and never reused after deletion

**Independent Test**: Add tasks 1,2,3, delete task 2, add new task - gets ID 4, not 2

### Implementation for User Story 4

- [x] T014 [US4] Include next_id in JSON save format in src/services.py
- [x] T015 [US4] Load next_id from JSON on startup in src/services.py
- [x] T016 [US4] Verify ID counter persists correctly across restarts

**Checkpoint**: User Story 4 complete - task IDs are stable

---

## Phase 7: Error Handling (Edge Cases)

**Purpose**: Handle corrupted files and permission errors gracefully

- [x] T017 Handle JSONDecodeError with clear error message in src/services.py
- [x] T018 Handle PermissionError with clear error message in src/services.py
- [x] T019 Handle invalid JSON structure (missing keys) in src/services.py

**Checkpoint**: All error cases handled gracefully

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and documentation

- [x] T020 Run manual validation against all 10 test scenarios from plan.md
- [x] T021 Update README.md with persistence notes
- [x] T022 Verify CLI help text still correct

**Checkpoint**: Phase II complete - all quality gates passed

---

## Dependencies & Execution Order

### Phase Dependencies

```text
Phase 1 (Setup)
    │
    ▼
Phase 2 (Foundational) ──── BLOCKS ALL USER STORIES
    │
    ├──► Phase 3 (US1: Persist) ────┐
    │                               │
    ├──► Phase 4 (US2: Auto-Save) ──┼──► Sequential (US2 depends on US1)
    │                               │
    ├──► Phase 5 (US3: First Run) ──┤
    │                               │
    └──► Phase 6 (US4: ID Stable) ──┘
                                    │
                                    ▼
                             Phase 7 (Error Handling)
                                    │
                                    ▼
                             Phase 8 (Polish)
```

### User Story Dependencies

| Story | Depends On | Can Parallel With |
|-------|------------|-------------------|
| US1 (Persist) | Phase 2 only | None (first story) |
| US2 (Auto-Save) | US1 (needs _save method) | None |
| US3 (First Run) | Phase 2 only | US4 (different logic) |
| US4 (ID Stable) | Phase 2 only | US3 (different logic) |

**Note**: US1 and US2 are both P1 priority but MUST be sequential since US2 adds _save() calls that depend on US1's _save() implementation.

### Within Each User Story

1. Service method implementation first
2. Integration with existing methods second
3. Verification third

---

## Parallel Execution Examples

### Phase 2 (Foundational)

```bash
# These can run in parallel (different methods in same file):
T002: Add to_dict() method
T003: Add from_dict() classmethod
```

### User Stories (After Phase 2)

```bash
# US3 and US4 can run in parallel:
Agent A: T012 → T013 (US3: First Run)
Agent B: T014 → T015 → T016 (US4: ID Stable)

# US1 and US2 are sequential:
T004 → T005 → T006 → T007 (US1)
  ↓
T008 → T009 → T010 → T011 (US2)
```

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 1: Setup (T001)
2. Complete Phase 2: Foundational (T002-T003)
3. Complete Phase 3: User Story 1 - Persist (T004-T007)
4. Complete Phase 4: User Story 2 - Auto-Save (T008-T011)
5. **STOP and VALIDATE**: Test persistence across restarts
6. Demo MVP if ready

### Incremental Delivery

1. Setup + Foundational → Serialization ready
2. US1 (Persist) → Can load/save tasks
3. US2 (Auto-Save) → Changes persist immediately → **MVP Complete!**
4. US3 (First Run) → Works without existing file
5. US4 (ID Stable) → IDs never reused
6. Error Handling → Graceful failures
7. Polish → Documentation and validation

### Single Developer Path

Execute tasks in order: T001 → T002 → ... → T022

---

## Task Summary

| Phase | Tasks | Parallel Opportunities |
|-------|-------|------------------------|
| Setup | 1 | None |
| Foundational | 2 | T002-T003 parallel (different methods) |
| US1 (Persist) | 4 | None within story |
| US2 (Auto-Save) | 4 | T008-T011 parallel (different methods) |
| US3 (First Run) | 2 | Can parallel with US4 |
| US4 (ID Stable) | 3 | Can parallel with US3 |
| Error Handling | 3 | T017-T019 parallel |
| Polish | 3 | T021-T022 parallel |
| **Total** | **22** | **4 parallel groups** |

---

## Notes

- No automated tests in Phase II (manual validation only per plan.md)
- All tasks reference exact file paths
- Story labels [US1-US4] enable traceability to spec.md
- Each user story is independently testable
- Commit after each task or logical group
- Stop at any checkpoint to validate
- US1 and US2 are BOTH P1 but sequential due to method dependency

---

**Tasks Version**: 1.0.0
**Author**: Claude Code
**Generated**: 2025-12-31
