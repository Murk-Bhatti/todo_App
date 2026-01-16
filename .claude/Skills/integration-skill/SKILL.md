
---

### **5. Integration Skill – integration-skill.md**
```markdown
---
name: integration-skill
description: Connect frontend and backend, validate API contracts, and test integration flows.
---

# Integration Skill – Frontend & Backend

## Instructions
1. **API Consumption**
   - Fetch data from backend correctly
   - Handle loading and error states
   - Validate API responses

2. **Integration Testing**
   - Check CRUD flows end-to-end
   - Confirm data persistence and correctness

3. **Error Handling**
   - Catch and propagate errors gracefully
   - Validate edge cases

4. **Best Practices**
   - Keep frontend and backend decoupled
   - Maintain consistent data formats
   - Document integration assumptions

## Example
```js
const todos = await fetch("/api/todos").then(res => res.json());
