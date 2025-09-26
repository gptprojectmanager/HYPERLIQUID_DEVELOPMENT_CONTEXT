---
created: 2025-09-24T16:28:04Z
last_updated: 2025-09-24T16:28:04Z
version: 1.0
author: Claude Code PM System
---

# Project Structure

## Repository Organization

**DevTeam1** is organized as a comprehensive development environment with four major subsystems:

### Root Directory Structure
```
devteam1/
├── .claude/                    # Claude Code configuration and commands
├── calculator/                 # Example Python project
├── ai_docs/                   # Documentation systems
├── .serena/                   # Serena MCP memories
├── node_modules/              # Node.js dependencies
├── .husky/                    # Git hooks
└── Configuration files        # package.json, .gitignore, etc.
```

## Core Claude Code System (.claude/)

### Command Structure
```
.claude/commands/
├── pm/                        # 38 CCPM project management commands
├── tdd/                       # 7 TDD workflow commands
├── undo/                      # 12 CCUndo safety commands
├── context/                   # 3 context management commands
└── testing/                   # 2 testing utilities
```

### Context Engineering PRP (NEW)
```
.claude/
├── templates/prp/             # Context Engineering PRP templates
│   ├── INITIAL.md            # Initial feature specification template
│   └── PRP.md                # Comprehensive PRP template
├── docs/prp/                 # Context Engineering documentation
│   └── README.md             # Integration and usage guide
├── context/                  # Epic-level context management
│   ├── epic-*/               # Per-epic context directories
│   │   ├── shared/           # Shared epic context
│   │   ├── agents/           # Agent-specific contexts
│   │   └── compressed/       # Compressed context cache
│   └── README.md             # General context documentation
├── cache/prp/                # Performance optimization cache
└── logs/                     # Performance monitoring
    └── prp_performance_*.json
```

### Automation Scripts
```
.claude/scripts/pm/
├── context-gather.sh         # Automated context analysis engine
├── epic-context-manager.sh   # Cross-agent coordination system
├── prd-parse.sh             # Enhanced PRD to PRP conversion
├── validation-loop.sh       # Multi-level testing validation
├── performance-optimizer.sh  # Performance optimization tools
├── sync.sh                  # GitHub synchronization
└── test_*.sh                # Comprehensive test suites
```

### Project Management Data
```
.claude/
├── prds/                     # Product Requirements Documents
├── epics/                    # Epic definitions and task tracking
├── agents/                   # 6 specialized AI agent definitions
├── workflows/                # 3 automated workflow definitions
└── rules/                    # Development rules and patterns
```

## Example Project (calculator/)

### Python Module Structure
```
calculator/
├── __init__.py               # Module initialization
├── operations.py             # Core arithmetic operations
└── cli.py                   # Interactive command-line interface
```

**Naming Patterns:**
- **Functions:** snake_case (add, subtract, multiply, divide)
- **Variables:** snake_case with type hints
- **Files:** snake_case.py
- **Documentation:** Comprehensive docstrings with examples

## Configuration Files

### Package Management
- `package.json` - Node.js dependencies and scripts
- No requirements.txt (Python dependencies managed separately)

### Development Tools
- `.editorconfig` - Consistent editor settings
- `.prettierrc` - Code formatting rules
- `.gitignore` - Git exclusion patterns
- `commitlint.config.js` - Commit message standards

### Git Hooks (.husky/)
- `pre-push` - Pre-push validation and testing

## File Organization Patterns

### Command Files
- **Location:** `.claude/commands/{category}/{command}.md`
- **Naming:** kebab-case with descriptive names
- **Structure:** Markdown with YAML frontmatter

### Epic/Task Files
- **Location:** `.claude/epics/{epic-name}/{task-number}.md`
- **Naming:** Numeric task identifiers
- **Frontmatter:** Status, dependencies, progress tracking

### Script Files
- **Location:** `.claude/scripts/{category}/{script-name}.sh`
- **Naming:** kebab-case with .sh extension
- **Structure:** Bash with comprehensive error handling

### Context Files
- **Location:** `.claude/context/`
- **Naming:** descriptive-purpose.md
- **Structure:** Markdown with ISO 8601 timestamps

## Directory Access Patterns

### Frequently Modified
- `.claude/epics/` - Active development tracking
- `.claude/context/` - Session context updates
- `.claude/logs/` - Performance and operation logs

### Configuration/Template
- `.claude/templates/` - Reusable templates
- `.claude/commands/` - Command definitions (stable)
- `.claude/rules/` - Development rules (stable)

### Generated Content
- `.claude/cache/` - Performance optimization cache
- `.claude/logs/` - Automated logging output
- `.serena/memories/` - MCP memory storage

## Integration Points

### Context Engineering PRP
- **Input:** `.claude/prds/{feature}.md`
- **Process:** Context gathering, agent coordination, performance optimization
- **Output:** `.claude/context/epic-{feature}/` structure

### CCPM Workflow
- **Commands:** 38 project management commands
- **Data:** PRDs → Epics → Tasks → Issues → Code
- **Integration:** GitHub synchronization

### TDD Workflow
- **Commands:** 7 test-driven development commands
- **Integration:** Automatic test generation from specifications
- **Validation:** Multi-level testing with rollback protection