---
created: 2025-09-24T16:28:04Z
last_updated: 2025-09-24T16:28:04Z
version: 1.0
author: Claude Code PM System
---

# System Patterns

## Architectural Patterns

### Command Pattern Implementation
**Location:** `.claude/commands/*/`

All system functionality is implemented as discrete commands with consistent structure:
```yaml
---
allowed-tools: [Bash, Read, Write, LS]
---
# Command Name
Description
## Usage
## Instructions
```

**Pattern Benefits:**
- Modular functionality
- Consistent interface
- Tool-based execution control
- Markdown documentation integration

### Agent Coordination Pattern
**Location:** `.claude/agents/`, Context Engineering PRP system

**Specialized Agent Types:**
- **code-analyzer** - Deep code analysis and vulnerability detection
- **file-analyzer** - File content extraction and summarization
- **parallel-worker** - Concurrent task execution in git worktrees
- **test-runner** - Multi-framework test execution and analysis
- **test-generator** - Automated test generation from specifications
- **tdd-agent** - TDD workflow coordination and test strategy

**Coordination Mechanism:**
```bash
# Epic-level context sharing
.claude/context/epic-{name}/
├── shared/           # Cross-agent context
├── agents/          # Agent-specific contexts
└── compressed/      # Performance-optimized cache
```

### Template System Pattern
**Location:** `.claude/templates/prp/`

**Reusable Templates:**
- `INITIAL.md` - Feature request specification
- `PRP.md` - Comprehensive Context Engineering template

**Variable Substitution:**
- `${feature_name}` - Dynamic feature naming
- `${timestamp}` - Real datetime integration
- `${confidence_score}` - Context quality metrics

## Data Flow Architecture

### PRD → Epic → Task → Issue → Code Pipeline

```mermaid
PRD Creation → Context Engineering PRP → Epic Decomposition → Task Assignment → Implementation → GitHub Sync
```

**Data Persistence:**
- **PRDs:** `.claude/prds/{feature}.md` - Requirements documentation
- **Epics:** `.claude/epics/{epic}/` - Implementation planning
- **Context:** `.claude/context/epic-{epic}/` - Agent coordination
- **Logs:** `.claude/logs/` - Performance and operation tracking

### Context Engineering Data Flow

```bash
# Input: PRD file
/pm:prd-parse feature.md

# Process: Context generation
context-gather.sh --feature name --output context.json
# → Automatic codebase analysis
# → Documentation extraction
# → Confidence scoring

# Output: Structured context
.claude/context/epic-{feature}/shared/context.json
```

## Error Handling Patterns

### Fail-Fast Philosophy
**Implementation:** All scripts use `set -e` for immediate error termination
**Pattern:** Critical configuration errors stop execution immediately

```bash
# Example from epic-context-manager.sh
if [ -z "$EPIC_NAME" ]; then
    log_error "Epic name is required. Use --epic <name>"
    exit 1
fi
```

### Graceful Degradation
**Pattern:** Optional features continue execution with warnings
**Example:** Missing `jq` command falls back to Python JSON processing

### User-Friendly Error Messages
**Pattern:** Structured error output with actionable guidance
```bash
log_error "PRD file not found: $ARGUMENTS"
echo "First create it with: /pm:prd-new $ARGUMENTS"
```

## Testing Patterns

### Test-First Development (TDD)
**Pattern:** All functionality requires failing tests before implementation

**TDD Cycle Implementation:**
1. **Red Phase:** Write failing test
2. **Green Phase:** Minimal implementation to pass
3. **Refactor Phase:** Code quality improvement

**Hook Integration:** TDD violations blocked by Claude Code hooks

### Comprehensive Test Coverage
**Pattern:** Multiple test files per component

**Test Naming Convention:**
- `test_{component}.sh` - Core functionality tests
- `test_{integration}.sh` - Integration testing
- `test_all_{system}.sh` - Comprehensive test suites

### Verbose Testing for Debugging
**Pattern:** Tests include detailed output for troubleshooting
```bash
if [ $exit_code -ne 0 ]; then
    echo "❌ FAIL: Expected behavior not met"
    echo "  Exit code: $exit_code"
    echo "  Output: $output"
fi
```

## Performance Optimization Patterns

### Intelligent Caching
**Location:** `.claude/cache/prp/`
**Pattern:** Frequency-based caching with automatic expiration

```bash
# Cache configuration
CACHE_EXPIRY_HOURS=24
MAX_CACHE_SIZE_MB=100
```

### Memory Usage Optimization
**Pattern:** Context compression and dynamic pruning
- **Compression:** Reduce memory footprint by 30%
- **Pruning:** Remove irrelevant data based on relevance, recency, frequency
- **Lazy Loading:** Load context data on-demand

### Performance Monitoring
**Pattern:** Baseline tracking and continuous monitoring
```json
{
  "performance_metrics": {
    "context_loading": {
      "baseline_time_seconds": 2.5,
      "target_time_seconds": 1.75
    }
  }
}
```

## Security Patterns

### Resource Cleanup
**Pattern:** Always clean up temporary files and connections
```bash
# Cleanup trap pattern
cleanup() {
    rm -f /tmp/temp_file
}
trap cleanup EXIT
```

### Input Validation
**Pattern:** Validate all user inputs and parameters
```bash
if [ $# -eq 0 ]; then
    echo "ERROR: Input file required" >&2
    exit 1
fi
```

### No Resource Leaks
**Pattern:** Explicit cleanup of all resources
- Database connections closed
- File handles released
- Temporary files removed
- Background processes terminated

## Integration Patterns

### GitHub Synchronization
**Pattern:** Bidirectional sync with conflict resolution
- **Local → GitHub:** Push epic and task updates
- **GitHub → Local:** Pull issue and status changes
- **Conflict Resolution:** Manual merge with user confirmation

### Context Engineering Integration
**Pattern:** Seamless integration with existing CCPM workflow
```bash
# Enhanced workflow maintains backward compatibility
/pm:prd-parse feature-name  # Now includes Context Engineering PRP
# Traditional CCPM commands unchanged
```

### Multi-Language Support
**Pattern:** Internationalization through configuration
- **Languages:** EN (default), JP, FR, ES, DE
- **Command:** `/undo:language <lang>` for interface switching
- **Implementation:** Localized error messages and UI text

## Design Principles Applied

### Single Responsibility
**Pattern:** Each script/command has one clear purpose
- `context-gather.sh` - Only context analysis
- `epic-context-manager.sh` - Only context coordination
- `prd-parse.sh` - Only PRD to PRP conversion

### Don't Repeat Yourself (DRY)
**Pattern:** Reusable functions and templates
- Common logging functions across scripts
- Template system for consistent document structure
- Shared configuration and constants

### Separation of Concerns
**Pattern:** Clear boundaries between system components
- **Data Layer:** JSON context storage
- **Processing Layer:** Bash automation scripts
- **Interface Layer:** Command definitions
- **Integration Layer:** GitHub and Claude Code APIs