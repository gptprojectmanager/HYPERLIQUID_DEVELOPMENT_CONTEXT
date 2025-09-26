# Context Engineering + CCPM Integration Workflow

## Overview
Unified workflow that integrates Context Engineering PRP generation with existing CCPM system, eliminating duplication between PRD and INITIAL.md.

## Prerequisites
- CCPM system configured
- Examples folder with code patterns
- Documentation available

## Workflow Steps

### 1. PRD Creation (Standard CCPM)
```bash
/pm:prd-new <feature-name>
```
- Creates comprehensive PRD in `.claude/prds/<feature-name>.md`
- **Replaces** INITIAL.md - no duplication needed
- Contains all requirements, constraints, success criteria

### 2. Enhanced Epic Creation (CCPM + Context Engineering)
```bash
/pm:prd-parse <feature-name>
```
**Enhanced Process:**
1. **Loads PRD** from `.claude/prds/<feature-name>.md`
2. **Context Engineering Research** (4 phases):
   - **Codebase Analysis**: Search for similar patterns and conventions
   - **Examples Validation**: Check `examples/` folder for relevant patterns
   - **Documentation Research**: Validate external docs and find integration guides
   - **Technology Stack Analysis**: Review existing dependencies and toolchain
3. **Creates Enhanced Epic** with full context in `.claude/epics/<feature-name>/epic.md`

### 3. Task Decomposition & GitHub Sync
```bash
/pm:epic-oneshot <feature-name>
```
- Breaks epic into actionable tasks (informed by context research)
- Pushes epic and tasks to GitHub as issues
- Uses existing CCPM parallel task system

### 4. Implementation Execution (CCPM Parallel Agents)
```bash
/pm:issue-start 1234
```
- Launches specialized agents for task implementation
- **Leverages CCPM's proven parallel agent system**
- Agents work with full context from enhanced epic
- Uses Git worktrees for clean isolation

### 5. Progress Tracking & Completion
```bash
/pm:issue-sync 1234    # Update progress
/pm:epic-show <feature-name>   # Check overall status
```

## Integration Benefits

### ✅ **Eliminates Duplication**
- **Before**: INITIAL.md + PRD (same content)
- **After**: Only PRD (richer, structured)

### ✅ **Enhanced Context Within CCMP**
- Context Engineering research integrated into `/pm:prd-parse`
- Automatic codebase analysis and pattern identification
- Examples validation and documentation research
- Enhanced epics with full implementation context

### ✅ **Seamless CCPM Flow**
- Uses existing CCPM workflow completely
- Zero new commands needed
- Enhanced existing commands with Context Engineering power
- Natural progression: `prd-new → prd-parse → epic-oneshot → issue-start`

## Quality Gates

### Before Epic Creation (built into `/pm:prd-parse`)
- [ ] PRD exists and is complete
- [ ] At least 1 relevant example in `examples/`
- [ ] All documentation links accessible
- [ ] Codebase patterns identified and documented
- [ ] Project conventions analyzed and included

### Before Implementation
- [ ] Epic includes full context analysis
- [ ] All validation commands identified
- [ ] Implementation blueprint leverages existing patterns
- [ ] Success criteria include project-specific quality gates

## File Structure Integration

```
DevTeam1/
├── .claude/
│   ├── prds/<feature>.md           # CCPM PRD (primary source)
│   └── workflows/
│       └── context-engineering-ccpm.md # This workflow
├── PRPs/<feature>.md               # Generated from PRD
├── examples/                       # Code patterns (validated)
│   ├── README.md                  # Pattern documentation
│   └── calculator/                # Example patterns
└── <implementation-files>          # Generated code
```

## Error Handling

### Missing PRD
```
❌ PRD not found: <feature-name>
💡 Create it first: /pm:prd-new <feature-name>
```

### Missing Examples
```
⚠️ No relevant examples found in examples/
📝 Suggested: Create examples for [identified patterns]
```

### Poor Documentation
```
📋 Documentation gaps detected:
- Missing API docs for [service]
- No examples for [pattern]
💡 Add before generating PRP for better results
```

## Final Integrated Workflow

```bash
# Complete Context Engineering + CCPM Workflow
/pm:prd-new user-notifications     # Create PRD with requirements
/pm:prd-parse user-notifications   # Context research + Epic creation
/pm:epic-oneshot user-notifications # Task decomposition + GitHub sync
/pm:issue-start 1234               # Parallel agent implementation
```

## Implementation Complete ✅
- Context Engineering research integrated into `/pm:prd-parse`
- No new commands needed - uses existing CCPM workflow
- Leverages CCPM's proven parallel agent system
- Enhanced epics with full context for better implementation quality