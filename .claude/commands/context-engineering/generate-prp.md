# Create PRP from PRD

## Feature name: $ARGUMENTS

Generate a complete PRP for general feature implementation with thorough research. Read the PRD from `.claude/prds/$ARGUMENTS.md` first to understand requirements, then research patterns and documentation to create comprehensive implementation context.

The AI agent only gets the context you are appending to the PRP and training data. Assume the AI agent has access to the codebase and the same knowledge cutoff as you, so it's important that your research findings are included or referenced in the PRP. The Agent has WebSearch capabilities, so pass URLs to documentation and examples.

## Prerequisites Validation

**Before starting research, validate:**
1. **PRD exists**: Check `.claude/prds/$ARGUMENTS.md` exists
   - If not found: "❌ PRD not found: $ARGUMENTS. Create it first: /pm:prd-new $ARGUMENTS"
2. **Run validation**: Recommend running `/context-engineering:validate $ARGUMENTS` first for optimal results

## Research Process

1. **PRD Analysis**
   - Read and analyze `.claude/prds/$ARGUMENTS.md` thoroughly
   - Extract requirements, success criteria, constraints
   - Identify implementation complexity and patterns needed
   - Note documentation links and dependencies

2. **Codebase Analysis**
   - Search for similar features/patterns in the codebase
   - Check examples/ folder for relevant patterns
   - Identify files to reference in PRP
   - Note existing conventions to follow
   - Check test patterns for validation approach

2. **External Research**
   - Search for similar features/patterns online
   - Library documentation (include specific URLs)
   - Implementation examples (GitHub/StackOverflow/blogs)
   - Best practices and common pitfalls

3. **User Clarification** (if needed)
   - Specific patterns to mirror and where to find them?
   - Integration requirements and where to find them?

## PRP Generation

Using PRPs/templates/prp_base.md as template:

### Critical Context to Include and pass to the AI agent as part of the PRP
- **Documentation**: URLs with specific sections
- **Code Examples**: Real snippets from codebase
- **Gotchas**: Library quirks, version issues
- **Patterns**: Existing approaches to follow

### Implementation Blueprint
- Start with pseudocode showing approach
- Reference real files for patterns
- Include error handling strategy
- List tasks to be completed to fulfill the PRP in the order they should be completed

### Validation Gates (Must be Executable) eg for python
```bash
# Syntax/Style
ruff check --fix && mypy .

# Unit Tests
uv run pytest tests/ -v
```

*** CRITICAL AFTER YOU ARE DONE RESEARCHING AND EXPLORING THE CODEBASE BEFORE YOU START WRITING THE PRP ***

*** ULTRATHINK ABOUT THE PRP AND PLAN YOUR APPROACH THEN START WRITING THE PRP ***

## Output
Save as: `PRPs/{feature-name}.md`

## Quality Checklist
- [ ] All necessary context included
- [ ] Validation gates are executable by AI
- [ ] References existing patterns
- [ ] Clear implementation path
- [ ] Error handling documented

Score the PRP on a scale of 1-10 (confidence level to succeed in one-pass implementation using claude codes)

Remember: The goal is one-pass implementation success through comprehensive context.