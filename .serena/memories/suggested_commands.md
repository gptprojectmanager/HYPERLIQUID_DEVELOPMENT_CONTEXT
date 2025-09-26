# Suggested Commands for DevTeam1 Development

## Essential System Commands (Linux)
- `git` - Version control operations
- `ls` / `find` - File system navigation and search
- `cd` - Directory navigation
- `grep` / `rg` (ripgrep) - Text search in files
- `python -m py_compile` - Python syntax validation
- `date -u +"%Y-%m-%dT%H:%M:%SZ"` - ISO timestamp generation

## Development Commands

### Testing and Quality
- `npm run format` - Format code with prettier
- `npm run lint:python` - Python linting (via uv/ruff)
- `npm run test:python` - Python tests (via pytest)
- `python -m calculator.cli` - Run calculator demo

### DevTeam1 Project Management (CCPM)
- `/pm:init` - Initialize CCPM system
- `/pm:prd-new <name>` - Create new PRD with brainstorming
- `/pm:prd-parse <name>` - Convert PRD to epic
- `/pm:epic-sync <epic>` - Sync epic with GitHub
- `/pm:issue-start <number>` - Start work on GitHub issue
- `/pm:issue-close <number>` - Complete and close issue
- `/pm:status` - Show project status

### TDD Development
- `/tdd:spec-to-test` - Generate tests from specifications
- `/tdd:cycle-safe` - Safe TDD cycle with protection
- `/tdd:red` - Write failing tests
- `/tdd:green` - Implement minimal solution
- `/tdd:refactor` - Improve code quality

### Safety System (CCUndo)
- `/undo:checkpoint [name]` - Create named checkpoint
- `/undo:list` - Show available rollback operations
- `/undo:rollback [id]` - Rollback to previous state
- `/undo:setup` - Configure undo system

### Context Management
- `/context:create` - Create initial context documentation
- `/context:update` - Update context with current state
- `/context:prime` - Load context for new sessions

## Sub-Agent Commands
- Use **file-analyzer** for reading and summarizing files
- Use **code-analyzer** for code analysis and bug research  
- Use **test-runner** for test execution and result analysis

## File System Patterns
- Configuration: `.claude/` directory structure
- Commands: `.claude/commands/[namespace]/`
- Scripts: `.claude/scripts/[namespace]/`
- PRDs: `.claude/prds/`
- Epics: `.claude/epics/`
- Templates: `.claude/templates/`