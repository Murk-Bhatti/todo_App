
---

### **6. Validation Skill – validation-skill.md**
```markdown
---
name: validation-skill
description: Validate inputs, outputs, and state transitions across frontend, backend, and auth flows.
---

# Validation Skill – Input & State Validation

## Instructions
1. **Input Validation**
   - Ensure user inputs meet required formats
   - Reject invalid or missing data

2. **State Validation**
   - Confirm correct entity state transitions
   - Prevent inconsistent or impossible states

3. **Error Reporting**
   - Provide clear, actionable error messages
   - Log validation errors where appropriate

4. **Best Practices**
   - Validate at all layers (frontend, backend, DB)
   - Avoid silent failures
   - Use reusable validation functions

## Example
```python
def validate_todo_title(title: str):
    if not title.strip():
        raise ValueError("Todo title cannot be empty")
