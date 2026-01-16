# Implementation Plan: JSON Persistence for Todo CLI

**Branch**: `001-json-persistence` | **Date**: 2025-12-31 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-json-persistence/spec.md`

## Summary

Add JSON file persistence to the Phase I in-memory Todo CLI so tasks survive across program runs. The TaskService will be modified to load tasks from `todo_data.json` on initialization and save after every mutation (add, update, delete, complete). The CLI interface remains unchanged - persistence is transparent to users.

## Technical Context

**Language/Version**: Python 3.13+ (same as Phase I)
**Primary Dependencies**: Python standard library only (json module for serialization)
**Storage**: JSON file (`todo_data.json` in project root)
**Testing**: Manual CLI execution across multiple runs
**Target Platform**: Local execution (Windows/macOS/Linux)
**Project Type**: Single project (CLI application)
**Performance Goals**: File operations complete within 100ms for typical task lists
**Constraints**: No external dependencies, backward-compatible CLI interface
**Scale/Scope**: Single user, under 1000 tasks typical

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. Spec-First | Spec exists before plan | PASS - spec.md v1.0.0 complete |
| II. Agentic Dev Stack | Following Spec -> Plan -> Tasks -> Implement | PASS - currently in Plan phase |
| III. Simplicity First | Simplest viable solution | PASS - JSON file with stdlib only |
| IV. No Unauthorized Implementation | No features outside spec | PASS - implementing only FR-001 to FR-008 |
| V. Authority Hierarchy | Spec takes precedence | PASS - documented in plan |

**Quality Gates Alignment:**

| Gate | Requirement | Plan Alignment |
|------|-------------|----------------|
| QG-001 | All 5 features work | Same CLI commands, now with persistence |
| QG-002 | Invalid input handled | Error handling for file I/O added |
| QG-003 | Code matches specs | Minimal changes to existing structure |
| QG-004 | All artifacts exist | Updating existing src/ files |
| QG-005 | Python 3.13+ | Using pathlib, json, dataclasses |
| QG-006 | Human-readable output | CLI output unchanged |

## Architecture

```text
┌─────────────────────────────────────────────────────────────┐
│                        CLI Layer                             │
│                      (src/main.py)                          │
│  ┌─────────┬─────────┬─────────┬─────────┬─────────────┐   │
│  │   add   │  list   │ update  │ delete  │   complete  │   │
│  └────┬────┴────┬────┴────┬────┴────┬────┴──────┬──────┘   │
│       │         │         │         │           │           │
└───────┼─────────┼─────────┼─────────┼───────────┼───────────┘
        │         │         │         │           │
        ▼         ▼         ▼         ▼           ▼
┌─────────────────────────────────────────────────────────────┐
│                      Service Layer                           │
│                    (src/services.py)                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                   TaskService                         │   │
│  │  ┌──────────────────────────────────────────────┐    │   │
│  │  │  __init__(): load from JSON                   │    │   │
│  │  │  _save(): write to JSON after mutations       │    │   │
│  │  └──────────────────────────────────────────────┘    │   │
│  │                                                       │   │
│  │  Methods (call _save after mutation):                │   │
│  │  ┌──────────┬──────────┬──────────┬──────────────┐   │   │
│  │  │add_task()│get_tasks()│update()  │toggle_complete│   │   │
│  │  │  +save   │ (no save)│  +save   │    +save     │   │   │
│  │  │          │          │delete()  │              │   │   │
│  │  │          │          │  +save   │              │   │   │
│  │  └──────────┴──────────┴──────────┴──────────────┘   │   │
│  │                                                       │   │
│  │  Storage: Dict[int, Task]    ID Counter: int          │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
        │                                         ▲
        ▼                                         │
┌─────────────────────────────────────────────────────────────┐
│                     Storage Layer (NEW)                      │
│                    (todo_data.json)                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  {                                                    │   │
│  │    "next_id": 4,                                      │   │
│  │    "tasks": [                                         │   │
│  │      {"id": 1, "title": "...", "description": "...",  │   │
│  │       "completed": false},                            │   │
│  │      ...                                              │   │
│  │    ]                                                  │   │
│  │  }                                                    │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────┐
│                       Model Layer                            │
│                     (src/models.py)                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  @dataclass                                           │   │
│  │  class Task:                                          │   │
│  │      id: int                                          │   │
│  │      title: str                                       │   │
│  │      description: str = ""                            │   │
│  │      completed: bool = False                          │   │
│  │                                                       │   │
│  │  + to_dict() method for JSON serialization            │   │
│  │  + from_dict() class method for deserialization       │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Project Structure

### Documentation (this feature)

```text
specs/001-json-persistence/
├── spec.md              # Feature specification (v1.0.0)
├── plan.md              # This file
├── research.md          # Design decisions
├── data-model.md        # JSON schema definition
├── quickstart.md        # Usage guide with persistence
└── tasks.md             # Task breakdown (generated by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker (unchanged)
├── main.py              # CLI entry point (unchanged interface)
├── models.py            # Task dataclass + serialization methods
└── services.py          # TaskService with load/save logic

todo_data.json           # Runtime data file (created automatically)
```

**Structure Decision**: Minimal modification to existing Phase I structure. Only src/models.py and src/services.py require changes. The JSON file is created at runtime in project root.

## Design Decisions

### Decision 1: JSON File Location

| Option | Description | Chosen |
|--------|-------------|--------|
| A | Project root (`todo_data.json`) | Yes |
| B | Hidden file (`.todo_data.json`) | No |
| C | User home directory | No |

**Rationale**: Project root is simplest, visible to users, and matches spec requirement. Hidden files add complexity. User home requires path resolution.

### Decision 2: Serialization Approach

| Option | Description | Chosen |
|--------|-------------|--------|
| A | Add to_dict()/from_dict() to Task dataclass | Yes |
| B | Use dataclasses.asdict() only | No |
| C | Create separate serializer class | No |

**Rationale**: Adding methods to Task keeps serialization logic with the data structure. asdict() alone doesn't handle deserialization. Separate serializer adds unnecessary abstraction.

### Decision 3: Save Timing

| Option | Description | Chosen |
|--------|-------------|--------|
| A | Save after every mutation | Yes |
| B | Save on exit only | No |
| C | Periodic auto-save | No |

**Rationale**: Immediate save ensures data integrity even on crash. Exit-only risks data loss. Periodic save adds complexity and still risks loss.

### Decision 4: Error Handling for Corrupted JSON

| Option | Description | Chosen |
|--------|-------------|--------|
| A | Display error, exit with code 1 | Yes |
| B | Reset to empty state silently | No |
| C | Prompt user for action | No |

**Rationale**: Clear error message respects user data. Silent reset could cause confusion. Interactive prompts conflict with CLI automation use cases.

### Decision 5: File Not Found Handling

| Option | Description | Chosen |
|--------|-------------|--------|
| A | Start with empty state, create on first save | Yes |
| B | Create empty file on startup | No |
| C | Require manual file creation | No |

**Rationale**: First-run experience should be seamless. Creating empty file on startup creates unnecessary file. Manual creation is poor UX.

## CLI Command Interface

| Command | Changes | Persistence Behavior |
|---------|---------|---------------------|
| `add` | None | Saves immediately after adding |
| `list` | None | Reads from loaded state |
| `update` | None | Saves immediately after updating |
| `delete` | None | Saves immediately after deleting |
| `complete` | None | Saves immediately after toggling |

**Error Messages (NEW):**
- Corrupted JSON → "Error: Data file is corrupted. Please fix or delete todo_data.json"
- Permission error → "Error: Cannot access todo_data.json - check file permissions"

## Implementation Phases

### Phase 1: Model Enhancement

- Add `to_dict()` method to Task dataclass
- Add `from_dict()` class method to Task dataclass
- Maintain backward compatibility

### Phase 2: Service Layer Persistence

- Add `_load()` method to TaskService
- Add `_save()` method to TaskService
- Modify `__init__()` to call `_load()`
- Modify all mutation methods to call `_save()`

### Phase 3: Error Handling

- Handle missing file (first run)
- Handle corrupted JSON
- Handle permission errors
- Handle disk full errors

### Phase 4: Validation

- Manual testing against all 10 test scenarios
- Verify quality gates pass
- Update README.md with persistence notes

## Testing Strategy

**Approach**: Manual CLI execution across multiple runs

**Test Scenarios**:

1. **Add multiple tasks** → Verify list shows all tasks in next run
2. **Update task** → Changes reflected in next run
3. **Delete task** → Task removed in next run
4. **Toggle complete** → State saved across runs
5. **Handle missing JSON** → Creates new file automatically
6. **Handle corrupted JSON** → Reports error clearly
7. **Invalid input handling** → Still works (empty title, invalid ID)
8. **CLI help text** → Remains correct
9. **All 5 commands** → Function as expected with persistence
10. **Multiple updates** → No data lost during rapid operations

## Complexity Tracking

> No violations detected. All decisions align with Constitution Principle III (Simplicity First).

| Aspect | Decision | Justification |
|--------|----------|---------------|
| Files modified | 2 source files | Minimal change footprint |
| New dependencies | None (stdlib json) | NFR-002 compliance |
| New abstractions | 2 methods on Task | Serialization collocated with data |
| Error handling | Simple exit with message | Appropriate for CLI tool |

---

**Plan Version**: 1.0.0
**Author**: Claude Code
**Status**: Ready for /sp.tasks
