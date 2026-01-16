# Research: JSON Persistence for Todo CLI

**Feature**: 001-json-persistence
**Date**: 2025-12-31
**Purpose**: Document design decisions and alternatives considered

## Research Summary

This document captures the technical research conducted during planning for adding JSON persistence to the Todo CLI. All decisions prioritize simplicity per Constitution Principle III.

---

## Decision 1: JSON File Location

**Question**: Where should the data file be stored?

**Options Evaluated**:

| Option | Pros | Cons |
|--------|------|------|
| Project root (`todo_data.json`) | Simple, visible, portable with project | Visible to users (may clutter) |
| Hidden file (`.todo_data.json`) | Less visible clutter | Harder to find for debugging |
| User home directory (`~/.todo_data.json`) | Persists across projects | Complex path resolution, not portable |
| XDG config directory | Standards-compliant | Over-engineered for scope |

**Decision**: Project root (`todo_data.json`)

**Rationale**:
- Matches spec requirement explicitly
- Simplest implementation (no path resolution needed)
- Visible for debugging and manual inspection
- Portable with project directory

---

## Decision 2: JSON Schema Design

**Question**: How should the JSON file be structured?

**Options Evaluated**:

| Option | Structure | Pros | Cons |
|--------|-----------|------|------|
| A | `{"next_id": N, "tasks": [...]}` | Preserves ID counter, clean | Slightly more complex |
| B | `[{task1}, {task2}, ...]` | Simplest structure | Loses ID counter on restart |
| C | `{"metadata": {...}, "tasks": [...]}` | Extensible | Over-engineered |

**Decision**: Option A - Object with next_id and tasks array

**Rationale**:
- Preserves `_next_id` counter across restarts (FR-004 requirement)
- Clean, flat structure that's easy to understand
- Allows future metadata without breaking changes
- Maintains ID stability per spec requirement

**Schema**:
```json
{
  "next_id": 4,
  "tasks": [
    {
      "id": 1,
      "title": "Task title",
      "description": "Optional description",
      "completed": false
    }
  ]
}
```

---

## Decision 3: Serialization Method

**Question**: How should Task objects be converted to/from JSON?

**Options Evaluated**:

| Option | Approach | Pros | Cons |
|--------|----------|------|------|
| A | `to_dict()`/`from_dict()` on Task | Explicit, testable, self-documenting | Two methods to maintain |
| B | `dataclasses.asdict()` only | One-liner for serialization | No deserialization, loses type info |
| C | Custom JSONEncoder | Automatic serialization | Magic, harder to debug |
| D | Pydantic models | Validation built-in | New dependency (violates NFR-002) |

**Decision**: Option A - Add `to_dict()` and `from_dict()` methods to Task dataclass

**Rationale**:
- Keeps serialization logic with the data it serializes
- Explicit is better than implicit (Pythonic)
- Easy to test and understand
- No external dependencies

---

## Decision 4: Save Timing

**Question**: When should data be written to disk?

**Options Evaluated**:

| Option | Trigger | Data Safety | Performance |
|--------|---------|-------------|-------------|
| A | After every mutation | High (crash-safe) | Slightly slower |
| B | On program exit | Low (loses data on crash) | Faster |
| C | Periodic (every N seconds) | Medium | Complex |
| D | Explicit save command | User-controlled | Requires CLI change |

**Decision**: Option A - Save after every mutation

**Rationale**:
- Matches spec requirement (FR-002: save after every operation)
- Crash-safe - no data loss even on abrupt termination
- Simple implementation - call `_save()` at end of each mutation
- Performance is acceptable for CLI use case (file writes are fast for small files)

---

## Decision 5: Error Handling Strategy

**Question**: How should file I/O errors be handled?

**Scenarios Considered**:

| Scenario | Handling | Exit Code |
|----------|----------|-----------|
| File not found (first run) | Start empty, create on first save | 0 |
| Corrupted JSON | Error message, exit | 1 |
| Permission denied | Error message, exit | 1 |
| Disk full | Error message, exit | 1 |
| Invalid JSON structure | Error message, exit | 1 |

**Decision**: Clear error messages and exit with code 1 for all file errors except missing file

**Rationale**:
- Respects user data - never silently delete or reset
- Clear error messages help users diagnose issues
- Exit codes enable scripting and automation
- Missing file is not an error - expected on first run

**Error Messages**:
- `"Error: Data file is corrupted. Please fix or delete todo_data.json"`
- `"Error: Cannot access todo_data.json - check file permissions"`
- `"Error: Cannot save data - disk may be full"`

---

## Decision 6: File Write Strategy

**Question**: How should JSON be written to prevent data corruption?

**Options Evaluated**:

| Option | Method | Safety | Complexity |
|--------|--------|--------|------------|
| A | Direct write | Low (partial write = corruption) | Simple |
| B | Write to temp, then rename | High (atomic on most systems) | Medium |
| C | Write-ahead log | Very high | Over-engineered |

**Decision**: Option A - Direct write (for Phase II scope)

**Rationale**:
- Simplest implementation
- For small files (<100KB typical), partial writes are extremely rare
- Atomic rename adds complexity that may not work on all Windows systems
- Can upgrade to atomic write in future phase if needed

**Note**: This decision prioritizes simplicity over absolute safety per Constitution Principle III. The risk is acceptable for a personal todo CLI.

---

## Python Standard Library Research

### json Module

**Capabilities Used**:
- `json.dump()` - Write Python dict to file
- `json.load()` - Read file to Python dict
- `json.JSONDecodeError` - Handle malformed JSON

**Best Practices**:
- Use `indent=2` for human-readable output
- Use `ensure_ascii=False` to support Unicode
- Always use `with` statement for file handling
- Catch `JSONDecodeError` explicitly

### pathlib Module

**Capabilities Used**:
- `Path.exists()` - Check if file exists
- `Path.read_text()` / `Path.write_text()` - File I/O

**Decision**: Use `pathlib.Path` for cleaner cross-platform path handling

---

## Alternatives Rejected

### SQLite Instead of JSON
- **Why considered**: Better for large datasets, built into Python
- **Why rejected**: Over-engineered for <1000 tasks, JSON is human-readable

### YAML Instead of JSON
- **Why considered**: More human-friendly format
- **Why rejected**: Requires PyYAML (external dependency), JSON is sufficient

### pickle Instead of JSON
- **Why considered**: Native Python serialization
- **Why rejected**: Not human-readable, security concerns, not portable

---

**Research Version**: 1.0.0
**Author**: Claude Code
