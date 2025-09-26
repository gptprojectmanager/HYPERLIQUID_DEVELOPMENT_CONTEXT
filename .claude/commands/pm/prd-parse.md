---
allowed-tools: Bash, Read, Write, LS
---

# PRD Parse

Convert PRD to technical implementation epic.

## Usage
```
/pm:prd-parse <feature_name>
```

## Required Rules

**IMPORTANT:** Before executing this command, read and follow:
- `.claude/rules/datetime.md` - For getting real current date/time

## Preflight Checklist

Before proceeding, complete these validation steps.
Do not bother the user with preflight checks progress ("I'm not going to ..."). Just do them and move on.

### Validation Steps
1. **Verify <feature_name> was provided as a parameter:**
   - If not, tell user: "❌ <feature_name> was not provided as parameter. Please run: /pm:prd-parse <feature_name>"
   - Stop execution if <feature_name> was not provided

2. **Verify PRD exists:**
   - Check if `.claude/prds/$ARGUMENTS.md` exists
   - If not found, tell user: "❌ PRD not found: $ARGUMENTS. First create it with: /pm:prd-new $ARGUMENTS"
   - Stop execution if PRD doesn't exist

3. **Validate PRD frontmatter:**
   - Verify PRD has valid frontmatter with: name, description, status, created
   - If frontmatter is invalid or missing, tell user: "❌ Invalid PRD frontmatter. Please check: .claude/prds/$ARGUMENTS.md"
   - Show what's missing or invalid

4. **Check for existing epic:**
   - Check if `.claude/epics/$ARGUMENTS/epic.md` already exists
   - If it exists, ask user: "⚠️ Epic '$ARGUMENTS' already exists. Overwrite? (yes/no)"
   - Only proceed with explicit 'yes' confirmation
   - If user says no, suggest: "View existing epic with: /pm:epic-show $ARGUMENTS"

5. **Verify directory permissions:**
   - Ensure `.claude/epics/` directory exists or can be created
   - If cannot create, tell user: "❌ Cannot create epic directory. Please check permissions."

## Context Engineering Research

Before creating the technical implementation epic, conduct comprehensive research to ensure the epic leverages existing patterns, follows project conventions, and includes all necessary context for successful implementation.

### Research Phase 1: Codebase Analysis
1. **Search for similar patterns** in the codebase:
   ```bash
   # Search for similar implementations or features
   find . -name "*.py" -o -name "*.js" -o -name "*.ts" | head -20
   ```
   - Look for existing implementations that solve similar problems
   - Identify architectural patterns to follow
   - Note integration points with existing systems
   - Document conventions for imports, error handling, testing

2. **Analyze project structure**:
   - Review existing modules and their organization
   - Identify where new functionality should be placed
   - Check for existing utility functions to reuse
   - Note naming conventions and code style patterns

### Research Phase 2: Examples Validation
1. **Check examples folder** for relevant patterns:
   ```bash
   ls -la examples/ && find examples/ -type f -name "*.py" -o -name "*.js" -o -name "*.md"
   ```
   - Identify code examples that demonstrate project patterns
   - Note testing approaches and conventions
   - Check for similar feature implementations
   - Document patterns that should be followed

2. **Validate example quality**:
   - Ensure examples are complete and follow best practices
   - Check if examples demonstrate error handling patterns
   - Note any missing patterns that would help implementation

### Research Phase 3: Documentation Research
1. **Extract documentation links** from PRD:
   ```bash
   grep -E "https?://[^\s)]+" ".claude/prds/$ARGUMENTS.md" || echo "No external docs found in PRD"
   ```
   - Validate all external documentation links are accessible
   - Research specific API documentation sections relevant to implementation
   - Note any integration requirements or constraints
   - Identify potential gotchas from documentation

2. **Check internal documentation**:
   - Look for relevant internal API docs or guides
   - Check if similar features are already documented
   - Note any architectural guidelines to follow

### Research Phase 4: Technology Stack Analysis
1. **Review existing dependencies**:
   ```bash
   # Check package files for tech stack
   find . -name "package.json" -o -name "requirements.txt" -o -name "Cargo.toml" | head -5
   ```
   - Identify existing libraries and frameworks in use
   - Check for similar functionality already available
   - Note version constraints and compatibility requirements

2. **Validate tool compatibility**:
   - Ensure new features work with existing toolchain
   - Check linting, testing, and build requirements
   - Note any new dependencies needed

### Research Summary
Create a research summary with:
- **Existing Patterns Found**: List similar implementations to reference
- **Project Conventions**: Document code style, testing patterns, error handling
- **Integration Points**: Identify where new code connects to existing systems
- **Validation Commands**: Note linting, testing, and build commands to use
- **Documentation Gaps**: List any missing documentation that affects implementation
- **Reusable Components**: Identify existing utilities and patterns to leverage

## Instructions

You are a technical lead converting a Product Requirements Document into a detailed implementation epic for: **$ARGUMENTS**

Using the research conducted above, ensure the epic leverages existing patterns, follows project conventions, and provides comprehensive context for implementation.

### 1. Read the PRD
- Load the PRD from `.claude/prds/$ARGUMENTS.md`
- Analyze all requirements and constraints
- Understand the user stories and success criteria
- Extract the PRD description from frontmatter

### 2. Technical Analysis
- Identify architectural decisions needed
- Determine technology stack and approaches
- Map functional requirements to technical components
- Identify integration points and dependencies

### 3. File Format with Frontmatter
Create the epic file at: `.claude/epics/$ARGUMENTS/epic.md` with this exact structure:

```markdown
---
name: $ARGUMENTS
status: backlog
created: [Current ISO date/time]
progress: 0%
prd: .claude/prds/$ARGUMENTS.md
github: [Will be updated when synced to GitHub]
---

# Epic: $ARGUMENTS

## Overview
Brief technical summary of the implementation approach

## Context Analysis
### Existing Patterns Found
- Similar implementations to reference and patterns to follow
- Architectural patterns already in use in the codebase

### Project Conventions
- Code style patterns (imports, naming, error handling)
- Testing approaches and patterns used
- Documentation standards to follow

### Integration Points
- How this feature connects to existing systems
- Reusable components and utilities to leverage
- Dependencies and compatibility requirements

## Architecture Decisions
- Key technical decisions and rationale informed by context research
- Technology choices that align with existing stack
- Design patterns to use (based on project conventions)

## Technical Approach
### Frontend Components
- UI components needed
- State management approach
- User interaction patterns

### Backend Services
- API endpoints required
- Data models and schema
- Business logic components

### Infrastructure
- Deployment considerations
- Scaling requirements
- Monitoring and observability

## Implementation Strategy
- Development phases
- Risk mitigation
- Testing approach

## Task Breakdown Preview
High-level task categories that will be created:
- [ ] Category 1: Description
- [ ] Category 2: Description
- [ ] etc.

## Dependencies
- External service dependencies
- Internal team dependencies
- Prerequisite work

## Success Criteria (Technical)
- Performance benchmarks
- Quality gates and validation commands (from context research)
- Acceptance criteria
- Test coverage requirements (based on project conventions)

## Estimated Effort
- Overall timeline estimate
- Resource requirements
- Critical path items
```

### 4. Frontmatter Guidelines
- **name**: Use the exact feature name (same as $ARGUMENTS)
- **status**: Always start with "backlog" for new epics
- **created**: Get REAL current datetime by running: `date -u +"%Y-%m-%dT%H:%M:%SZ"`
- **progress**: Always start with "0%" for new epics
- **prd**: Reference the source PRD file path
- **github**: Leave placeholder text - will be updated during sync

### 5. Output Location
Create the directory structure if it doesn't exist:
- `.claude/epics/$ARGUMENTS/` (directory)
- `.claude/epics/$ARGUMENTS/epic.md` (epic file)

### 6. Quality Validation

Before saving the epic, verify:
- [ ] All PRD requirements are addressed in the technical approach
- [ ] Task breakdown categories cover all implementation areas
- [ ] Dependencies are technically accurate
- [ ] Effort estimates are realistic
- [ ] Architecture decisions are justified

### 7. Post-Creation

After successfully creating the epic:
1. Confirm: "✅ Epic created: .claude/epics/$ARGUMENTS/epic.md"
2. Show summary of:
   - Number of task categories identified
   - Key architecture decisions
   - Estimated effort
3. Suggest next step: "Ready to break down into tasks? Run: /pm:epic-decompose $ARGUMENTS"

## Error Recovery

If any step fails:
- Clearly explain what went wrong
- If PRD is incomplete, list specific missing sections
- If technical approach is unclear, identify what needs clarification
- Never create an epic with incomplete information

Focus on creating a technically sound implementation plan that addresses all PRD requirements while being practical and achievable for "$ARGUMENTS".

## IMPORTANT:
- Aim for as few tasks as possible and limit the total number of tasks to 10 or less.
- When creating the epic, identify ways to simplify and improve it. Look for ways to leverage existing functionality instead of creating more code when possible.
