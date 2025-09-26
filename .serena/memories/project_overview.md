# DevTeam1 Project Overview

## Project Purpose
DevTeam1 is a comprehensive development environment management system that provides enterprise-grade tooling for safe, collaborative software development. It combines three major subsystems:

- **CCPM** (Claude Code Project Management) - 38 commands for project lifecycle management
- **TDD-Guard** - 7 commands for test-driven development workflow  
- **CCUndo** - 12 commands for granular undo/redo operations with team collaboration

## Tech Stack
- **Primary Language**: Python (with type hints, comprehensive docstrings)
- **Node.js**: For tooling and package management
- **Shell Scripts**: Bash scripts for command implementation
- **Documentation**: Markdown with frontmatter for structured data
- **Testing**: pytest for Python, multi-framework support
- **Code Quality**: prettier, eslint, husky for pre-commit hooks
- **Version Control**: Git with conventional commits

## Architecture
```
DevTeam1/
├── .claude/                    # Claude Code configuration and commands
│   ├── commands/               # 60+ commands across pm/, tdd/, undo/, context/, testing/
│   ├── agents/                 # 6 specialized AI agents
│   ├── workflows/              # 3 automated workflows
│   ├── scripts/                # Shell scripts for command implementation
│   ├── prds/                   # Product Requirements Documents
│   ├── epics/                  # Epic and task workspace
│   └── rules/                  # Development rules and patterns
├── calculator/                 # Example project demonstrating the system
├── ai_docs/                    # Comprehensive system documentation
└── node_modules/               # Node.js dependencies
```

## Core Concepts
- **PRD-driven development**: Requirements → Epic → Issues → Implementation
- **Context Engineering**: Comprehensive context management for AI assistants
- **Safety-first**: Complete undo/redo with checkpoint system
- **Multi-agent coordination**: Specialized agents for different tasks
- **Template-driven**: Structured markdown with frontmatter for consistency