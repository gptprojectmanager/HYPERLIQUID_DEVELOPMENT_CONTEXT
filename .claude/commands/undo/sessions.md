---
allowed-tools: Bash, Read
---

# Undo Sessions

Manage multiple ccundo sessions for cross-project operations.

## Usage
```
/undo:sessions [action] [session_id]
```

## Instructions

### 1. Determine Action
Parse first argument for action type:
- No argument or `list`: List all sessions
- `switch`: Switch to different session
- `current`: Show current session details

### 2. List Available Sessions
For list action:
```bash
echo "📊 CCUndo Sessions Overview"
echo "=========================="
echo ""

# List ccundo sessions
echo "🔥 Available Sessions:"
ccundo sessions || echo "Sessions command not available - using basic listing"

# Show current working directory context
echo ""
echo "📍 Current Context:"
echo "   Directory: $(pwd)"
echo "   Branch: $(git branch --show-current 2>/dev/null || echo 'Not a git repo')"
echo "   Project: $(basename $(pwd))"
```

### 3. Switch Session
For switch action:
```bash
if [ -z "$2" ]; then
    echo "❌ Error: Session ID required for switch"
    echo "Usage: /undo:sessions switch <session_id>"
    echo ""
    echo "📋 Available sessions:"
    ccundo sessions
    exit 1
fi

SESSION_ID="$2"
echo "🔄 Switching to session: $SESSION_ID"

# Attempt session switch
ccundo session "$SESSION_ID"
```

### 4. Show Current Session
For current action:
```bash
echo "📍 Current Session Details"
echo "========================="
echo ""

# Show current session info
echo "🎯 Session Information:"
echo "   Project Path: $(pwd)"
echo "   Git Branch: $(git branch --show-current 2>/dev/null || echo 'N/A')"
echo "   Session Time: $(date)"

echo ""
echo "📊 Session Statistics:"
ccundo list | head -1 || echo "No operations in current session"

# Count operations
TOTAL_OPS=$(ccundo list 2>/dev/null | wc -l || echo "0")
echo "   Total Operations: $TOTAL_OPS"
```

### 5. TDD Context Detection
```bash
echo ""
echo "🧪 TDD Context:"
if ccundo list 2>/dev/null | grep -q "test\|spec"; then
    echo "✅ TDD operations detected in session"
    echo "💡 Use '/undo:list' to see TDD checkpoints"
else
    echo "ℹ️  No TDD operations in current session"
fi
```

### 6. CCPM Context Detection
```bash
echo ""
echo "📋 CCPM Context:"
if git branch --show-current 2>/dev/null | grep -E "issue|#[0-9]+" > /dev/null; then
    ISSUE_NUM=$(git branch --show-current | grep -oE '#?[0-9]+' | head -1)
    echo "✅ Working on issue: $ISSUE_NUM"
    echo "💡 CCPM operations may be tracked"
else
    echo "ℹ️  No obvious issue context detected"
fi
```

### 7. Session Operations Summary
```bash
echo ""
echo "📋 Quick Actions:"
echo "• List operations: /undo:list"
echo "• Create checkpoint: /undo:checkpoint"
echo "• Switch sessions: /undo:sessions switch <session_id>"
```

### 8. Error Handling
Handle common session errors:
- Session not found: List available sessions
- No ccundo sessions support: Use directory-based approach
- Permission issues: Suggest troubleshooting steps

### 9. Cross-Session Integration
```bash
# Check for cross-session compatibility
echo ""
echo "🔄 Cross-Session Notes:"
echo "   Sessions are directory-based in ccundo"
echo "   Use '/undo:checkpoint' before switching projects"
echo "   Consider '/undo:export' for team sharing"
```

### 10. Team Collaboration Hints
```bash
echo ""
echo "👥 Team Collaboration:"
echo "   Use checkpoints for milestone sharing"
echo "   Export/import operations for team sync"
echo "   Directory isolation ensures session safety"
```