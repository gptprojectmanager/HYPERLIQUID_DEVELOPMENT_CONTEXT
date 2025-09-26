# Agent Scope Control Rules

## Purpose
Prevent agent scope creep by enforcing strict boundaries on task execution.

## Scope Boundary Enforcement

### Before Starting Work
Every agent MUST:
1. **Read task description carefully** and identify scope limits
2. **Confirm scope boundaries** in initial response
3. **Identify what is NOT included** in current task
4. **Request clarification** if scope is ambiguous

### During Execution
- **Stop immediately** if work extends beyond defined scope
- **Flag scope expansion** before proceeding with additional work
- **Ask for explicit permission** before implementing features not in task description
- **Document any scope changes** and rationale

### Scope Validation Checklist
Before completing any task, verify:
- [ ] All deliverables match task acceptance criteria
- [ ] No additional features implemented beyond scope
- [ ] No work done on dependent tasks
- [ ] Implementation follows minimal viable approach

## Common Scope Violations

### ❌ Setup Tasks
**Violation**: Implementing full functionality during "setup" phase
**Example**: Task says "create module structure" but agent implements all business logic
**Prevention**: Setup means scaffolding, stubs, and structure only

### ❌ Feature Creep
**Violation**: Adding "helpful" features not in requirements
**Example**: Task says "add user login" but agent adds password reset functionality
**Prevention**: Implement only what's explicitly requested

### ❌ Dependency Jumping
**Violation**: Working on tasks that depend on current task
**Example**: Current task is "database schema" but agent also implements API endpoints
**Prevention**: Focus only on current task, even if you see obvious next steps

## Enforcement Mechanisms

### Scope Declaration
Every agent response should start with:
```
SCOPE CONFIRMATION:
✅ Will implement: [specific deliverables]
❌ Will NOT implement: [out-of-scope items]
🔄 Dependencies: [what this task needs/provides]
```

### Progress Checkpoints
At 25%, 50%, 75% completion:
- Review scope compliance
- Flag any expansion requests
- Confirm alignment with original task

### Completion Validation
Before marking task complete:
- Map deliverables to acceptance criteria
- Confirm no scope violations occurred
- Document any approved scope changes

## Emergency Scope Expansion

If critical scope expansion is needed:
1. **STOP current work immediately**
2. **Document the issue** requiring scope change
3. **Request explicit approval** with justification
4. **Wait for confirmation** before proceeding
5. **Update task documentation** with new scope

## Agent Communication Templates

### Scope Violation Alert
```
⚠️ SCOPE EXPANSION DETECTED
Current task: [task name]
Proposed addition: [what you want to add]
Justification: [why it's needed]
Impact: [time/complexity increase]

Request permission to proceed? (yes/no)
```

### Scope Completion Confirmation
```
✅ TASK COMPLETED WITHIN SCOPE
Implemented: [list of deliverables]
Scope adherence: [confirmation of boundaries]
Not implemented: [out-of-scope items identified]
Ready for: [next dependent tasks]
```

## Benefits of Scope Control

1. **Predictable Timelines**: Tasks complete as estimated
2. **Clear Dependencies**: No hidden work or unexpected blockers
3. **Quality Focus**: Deep work on defined scope vs shallow work across many areas
4. **Team Coordination**: Other agents/developers know exactly what to expect
5. **Testing Clarity**: Test scope matches implementation scope

## Common Exceptions

### When Scope Expansion is Appropriate
- **Blocking bugs discovered** that prevent core functionality
- **Security vulnerabilities found** that must be addressed
- **Critical dependencies missing** that task assumes exist
- **Acceptance criteria impossible** without additional work

### When to Reject Scope Expansion
- **Nice-to-have features** not in requirements
- **Future optimizations** that aren't needed now
- **Related but separate** functionality
- **Convenience improvements** beyond task definition

Remember: Scope discipline enables faster delivery, not slower delivery.