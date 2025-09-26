# Error Recovery and Resilience Rules

## Purpose
Provide systematic error recovery mechanisms for CCPM workflow operations to handle partial failures gracefully.

## Error Recovery Principles

### 1. Fail-Safe Design
- Operations should be atomic where possible
- Partial states should be detectable and recoverable
- Critical data should be backed up before operations
- Clear rollback procedures for every major operation

### 2. User-Friendly Error Messages
- Explain what went wrong in plain language
- Provide specific steps to resolve the issue
- Suggest alternative approaches when possible
- Include relevant context (file paths, command options)

### 3. Graceful Degradation
- Continue with reduced functionality when possible
- Fall back to manual steps when automation fails
- Provide clear indication of what succeeded vs failed
- Enable partial recovery rather than complete restart

## Common Error Scenarios

### GitHub API Failures
**Symptoms**: `gh` commands fail with network/auth errors
**Recovery**:
```bash
# Check authentication
if ! gh auth status &>/dev/null; then
  echo "🔧 Re-authenticate with GitHub:"
  echo "   gh auth login"
  echo "   Then retry the operation"
  exit 1
fi

# Retry with exponential backoff
for i in {1..3}; do
  if command_that_failed; then
    break
  else
    echo "⏳ Retrying in $((i*2)) seconds..."
    sleep $((i*2))
  fi
done
```

### Partial Issue Creation
**Symptoms**: Some tasks created as GitHub issues, others failed
**Recovery**:
```bash
# Check which issues were created
echo "🔍 Checking partial sync status..."
created_issues=()
for task_file in .claude/epics/$epic/[0-9]*.md; do
  if grep -q "github:" "$task_file"; then
    issue_num=$(grep "github:" "$task_file" | grep -oE '[0-9]+$')
    created_issues+=($issue_num)
    echo "  ✅ Task $(basename "$task_file" .md) → Issue #$issue_num"
  else
    echo "  ❌ Task $(basename "$task_file" .md) not synced"
  fi
done

echo ""
echo "🔧 To complete sync:"
echo "   Run /pm:epic-sync $epic --continue"
```

### Git Operation Failures
**Symptoms**: Git commands fail due to conflicts, permissions, etc.
**Recovery**:
```bash
# Check git status and provide specific guidance
git_status=$(git status --porcelain 2>/dev/null || echo "ERROR")
if [ "$git_status" = "ERROR" ]; then
  echo "❌ Not in a git repository"
  echo "🔧 Fix: cd to your project directory"
elif [ -n "$git_status" ]; then
  echo "⚠️ Uncommitted changes detected:"
  git status --short
  echo ""
  echo "🔧 Options:"
  echo "   1. Commit changes: git add . && git commit -m 'Your message'"
  echo "   2. Stash changes: git stash push -m 'Temporary stash'"
  echo "   3. Reset changes: git reset --hard (⚠️ DESTRUCTIVE)"
fi
```

### Command Dependency Failures
**Symptoms**: Required commands (gh, git) not available or wrong version
**Recovery**:
```bash
# Check and guide installation
check_dependency() {
  local cmd=$1
  local install_guide=$2

  if ! command -v $cmd &>/dev/null; then
    echo "❌ $cmd not found"
    echo "🔧 Install: $install_guide"
    return 1
  else
    echo "✅ $cmd available"
    return 0
  fi
}

# Usage
check_dependency "gh" "https://cli.github.com/"
check_dependency "git" "Your system package manager"
```

## Recovery Mechanisms

### 1. Operation Checkpoints
Before major operations, create checkpoints:
```bash
# Before epic sync
cp -r .claude/epics/$epic /tmp/epic-backup-$(date +%s)
echo "📝 Checkpoint created at /tmp/epic-backup-*"

# Before file modifications
backup_file() {
  local file=$1
  cp "$file" "${file}.backup.$(date +%s)"
}
```

### 2. Retry Logic with Backoff
```bash
retry_with_backoff() {
  local max_attempts=3
  local delay=1
  local attempt=1

  while [ $attempt -le $max_attempts ]; do
    echo "🔄 Attempt $attempt/$max_attempts..."

    if "$@"; then
      echo "✅ Success on attempt $attempt"
      return 0
    else
      if [ $attempt -eq $max_attempts ]; then
        echo "❌ Failed after $max_attempts attempts"
        return 1
      fi

      echo "⏳ Waiting ${delay}s before retry..."
      sleep $delay
      delay=$((delay * 2))
      attempt=$((attempt + 1))
    fi
  done
}
```

### 3. Partial State Recovery
```bash
recover_partial_sync() {
  local epic=$1

  echo "🔍 Analyzing partial sync state for $epic..."

  # Find what was successfully created
  local synced=0
  local total=0

  for task_file in .claude/epics/$epic/[0-9]*.md; do
    [ -f "$task_file" ] || continue
    ((total++))

    if grep -q "github:" "$task_file"; then
      ((synced++))
      echo "  ✅ $(basename "$task_file" .md) synced"
    else
      echo "  ❌ $(basename "$task_file" .md) needs sync"
    fi
  done

  echo ""
  echo "📊 Status: $synced/$total tasks synced"

  if [ $synced -eq $total ]; then
    echo "✅ Epic fully synced"
    return 0
  elif [ $synced -gt 0 ]; then
    echo "⚠️ Partial sync detected"
    echo "🔧 Run: /pm:epic-sync $epic --continue"
    return 2
  else
    echo "❌ No tasks synced"
    echo "🔧 Run: /pm:epic-sync $epic"
    return 1
  fi
}
```

### 4. Environment Validation
```bash
validate_environment() {
  local errors=0

  echo "🔍 Validating environment..."

  # Check git repository
  if ! git rev-parse --git-dir &>/dev/null; then
    echo "❌ Not in a git repository"
    echo "🔧 Run: git init"
    ((errors++))
  fi

  # Check .claude directory
  if [ ! -d ".claude" ]; then
    echo "❌ .claude directory missing"
    echo "🔧 Run: /pm:init"
    ((errors++))
  fi

  # Check GitHub authentication
  if ! gh auth status &>/dev/null; then
    echo "❌ GitHub not authenticated"
    echo "🔧 Run: gh auth login"
    ((errors++))
  fi

  if [ $errors -eq 0 ]; then
    echo "✅ Environment ready"
    return 0
  else
    echo "❌ Found $errors issues"
    return $errors
  fi
}
```

## Error Message Templates

### Network/API Errors
```
❌ GitHub API Error
Problem: [specific error message]
Possible causes:
  • Network connectivity issues
  • GitHub service temporarily unavailable
  • Authentication token expired
  • Rate limiting

Try these steps:
  1. Check internet connection
  2. Re-authenticate: gh auth login
  3. Wait a few minutes and retry
  4. Check GitHub status: https://githubstatus.com/
```

### Permission Errors
```
❌ Permission Denied
Problem: [specific operation] failed
Location: [file/directory path]

Fix options:
  1. Check file permissions: ls -la [path]
  2. Ensure you own the directory: chown $USER [path]
  3. Check if files are readonly: chmod +w [path]
  4. Run from correct directory: cd [project-root]
```

### Configuration Errors
```
❌ Configuration Issue
Problem: [missing/invalid configuration]

Required setup:
  • Git configured: git config user.name "Your Name"
  • GitHub authenticated: gh auth status
  • Project initialized: /pm:init

Current status:
  [diagnostic information]
```

## Recovery Commands

### Emergency Reset
```bash
/pm:reset-epic <epic-name>  # Reset epic to pre-sync state
/pm:cleanup-partial        # Clean up partial operations
/pm:validate-state         # Check system integrity
```

### Safe Recovery
```bash
/pm:recover-sync <epic>     # Resume partial sync
/pm:fix-references         # Repair broken task references
/pm:rebuild-mapping        # Recreate GitHub issue mapping
```

## Prevention Strategies

1. **Pre-flight Validation**: Always check environment before operations
2. **Incremental Operations**: Break large operations into smaller steps
3. **State Tracking**: Maintain clear state indicators throughout operations
4. **User Confirmation**: Confirm destructive operations before proceeding
5. **Comprehensive Logging**: Log all operations for troubleshooting

Remember: Good error recovery makes the system resilient and user-friendly.