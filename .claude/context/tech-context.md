---
created: 2025-09-24T16:28:04Z
last_updated: 2025-09-24T16:28:04Z
version: 1.0
author: Claude Code PM System
---

# Technology Context

## Primary Technology Stack

### Core Languages
- **Python 3.x** - Primary development language for calculator demo and core logic
- **JavaScript/Node.js** - Development tooling and automation
- **Bash** - Automation scripts and system integration

### Package Management
- **Node.js (npm)** - Frontend tooling and development dependencies
- **uv** - Python package management (modern alternative to pip)
- **ruff** - Python linting and formatting

## Development Dependencies (package.json)

### Code Quality Tools
- **@commitlint/cli**: ^19.5.0 - Commit message standardization
- **@commitlint/config-conventional**: ^19.5.0 - Conventional commit config
- **eslint**: ^9.36.0 - JavaScript linting
- **prettier**: ^3.3.3 - Code formatting
- **lint-staged**: ^15.2.10 - Pre-commit hook integration
- **husky**: ^9.1.6 - Git hooks management

### Python Development Stack
- **uv** - Fast Python package installer and resolver
- **ruff** - Extremely fast Python linter and formatter (replaces flake8, black)
- **pytest** - Testing framework (inferred from scripts)

## Architecture Technologies

### Context Engineering PRP System
- **Bash scripting** - Core automation and system integration
- **Python 3** - Data processing and analysis
- **JSON** - Context data storage and agent communication
- **Markdown** - Documentation and template system

### Development Environment
- **Git** - Version control with GitHub integration
- **VS Code** - Primary IDE (inferred from .editorconfig)
- **Claude Code** - AI-assisted development workflow

## System Dependencies

### Required Commands
- `date` - ISO 8601 timestamp generation
- `git` - Version control operations
- `python3` / `python` - Python script execution
- `bc` - Mathematical calculations in bash scripts
- `find` - File system searching
- `grep` / `rg` (ripgrep) - Text searching

### Optional Enhancements
- `jq` - JSON processing (fallback to Python implemented)
- `timeout` - Command execution limits
- `docker` - Containerization (configured but not required)

## Performance Configuration

### Node.js Optimization
```json
{
  "scripts": {
    "format": "prettier --write .",
    "lint:python": "echo 'Python linting via uv/ruff'",
    "test:python": "echo 'Python tests via pytest'",
    "prepare": "husky"
  }
}
```

### Python Performance
- **Type hints** - Full type annotation for better performance and IDE support
- **Modern tooling** - uv for faster package management vs pip
- **ruff** - Rust-based linting for speed (10-100x faster than flake8)

### Context Engineering Performance Targets
- **Context Loading**: <1.75s (30% improvement target)
- **Memory Usage**: <20% increase over baseline
- **Agent Coordination**: Automated vs manual processes

## Development Workflow Technologies

### Git Integration
- **Conventional Commits** - Standardized commit messages
- **Pre-commit hooks** - Automated linting and formatting
- **GitHub Actions** - Continuous integration (configured)

### Testing Framework
- **pytest** - Python unit testing
- **Bash testing** - Custom test suites for shell scripts
- **TDD workflow** - Test-driven development with automated cycles

### Code Quality Standards
- **Prettier** - Consistent code formatting
- **ESLint** - JavaScript code quality
- **Ruff** - Python code quality and formatting
- **EditorConfig** - Cross-editor consistency

## Platform Compatibility

### Primary Platform
- **Linux** - Primary development and deployment platform
- **Bash 4+** - Shell scripting compatibility
- **Python 3.8+** - Modern Python features

### Cross-Platform Support
- **Windows** - PowerShell alternatives documented
- **macOS** - Full compatibility with Unix commands
- **Docker** - Containerization support available

## External Integrations

### GitHub Integration
- **API access** - Issue and epic synchronization
- **Webhooks** - Automated status updates
- **Actions** - CI/CD pipeline integration

### Claude Code Integration
- **MCP servers** - Multiple specialized servers
- **Agent coordination** - 6 specialized AI agents
- **Context optimization** - Intelligent context management

## Technology Evolution

### Recent Additions (Context Engineering PRP)
- **Epic-level context management** - Cross-agent coordination
- **Performance monitoring** - Baseline tracking and optimization
- **Template system** - Reusable PRP templates
- **Validation loops** - Multi-level testing automation

### Future Considerations
- **WebSocket support** - For user-notification feature real-time updates
- **Database integration** - For persistent notification storage
- **API framework** - For notification system backend
- **Frontend framework** - For notification UI components

## Dependency Management

### Node.js Dependencies
- **Development only** - No production Node.js dependencies
- **Peer dependencies** - Managed automatically
- **Security updates** - Regular dependency updates required

### Python Dependencies
- **Type hints** - Union types from typing module
- **Standard library** - Extensive use of built-in modules
- **External packages** - Minimal external dependencies philosophy

### System Dependencies
- **Git required** - Core functionality depends on git repository
- **Bash required** - Automation scripts require bash shell
- **Python 3 required** - Core calculator functionality and data processing