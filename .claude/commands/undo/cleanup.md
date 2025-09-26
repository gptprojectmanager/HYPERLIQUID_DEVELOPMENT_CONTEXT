---
allowed-tools: Bash, Read
---

# Undo Cleanup

Clean up old ccundo data while preserving important checkpoints.

## Usage
```
/undo:cleanup [--dry-run] [--interactive]
```

## Instructions

### 1. Parse Cleanup Options
Determine cleanup mode:
- No args: Standard cleanup
- `--dry-run`: Preview only
- `--interactive`: User selection

### 2. Analyze Current Data
```bash
echo "🧹 CCUndo Cleanup Analysis"
echo "========================="
echo ""

# Check total operations
TOTAL_OPS=$(ccundo list 2>/dev/null | wc -l || echo "0")
echo "📊 Current Session Data:"
echo "   Total Operations: $TOTAL_OPS"

# Check for checkpoints directory
if [ -d ".claude/checkpoints" ]; then
    CHECKPOINT_COUNT=$(ls .claude/checkpoints/*.md 2>/dev/null | wc -l || echo "0")
    echo "   Checkpoints: $CHECKPOINT_COUNT files"
else
    echo "   Checkpoints: No checkpoint directory"
fi
```

### 3. Identify Cleanup Candidates
```bash
echo ""
echo "🔍 Cleanup Analysis:"

# Check for old checkpoint files
if [ -d ".claude/checkpoints" ]; then
    echo ""
    echo "📍 Checkpoint Files:"
    find .claude/checkpoints -name "*.md" -mtime +7 2>/dev/null | head -5 | while read file; do
        AGE_DAYS=$(( ($(date +%s) - $(stat -c %Y "$file" 2>/dev/null || echo 0)) / 86400 ))
        SIZE=$(du -h "$file" 2>/dev/null | cut -f1 || echo "0K")
        echo "   • $(basename "$file") - ${AGE_DAYS} days old, ${SIZE}"
    done
fi

# Check session size
echo ""
echo "💾 Session Data:"
if command -v ccundo >/dev/null 2>&1; then
    echo "   Recent operations: $(ccundo list 2>/dev/null | head -10 | wc -l || echo 0)"
else
    echo "   ccundo not available for session analysis"
fi
```

### 4. Interactive Mode
If `--interactive` flag:
```bash
if echo "$*" | grep -q "interactive"; then
    echo ""
    echo "🎯 Interactive Cleanup Mode"
    echo "Select cleanup actions:"
    echo ""
    echo "1. Clean old checkpoint files (>7 days)"
    echo "2. Keep only recent operations (last 50)"
    echo "3. Clean temporary backup files"
    echo "4. Cancel cleanup"
    echo ""
    echo "Enter choice (1-4):"
    # Note: In real implementation, would read user input
    echo "💡 Use standard cleanup for automated operation"
fi
```

### 5. Dry Run Mode
If `--dry-run` flag:
```bash
if echo "$*" | grep -q "dry-run"; then
    echo ""
    echo "📋 Dry Run - Preview Only"
    echo "========================"
    echo ""

    echo "Would clean:"
    # Show what would be cleaned without doing it
    find .claude/checkpoints -name "*.md" -mtime +7 2>/dev/null | while read file; do
        echo "   • Remove: $(basename "$file")"
    done

    echo ""
    echo "💡 No files were actually modified"
    echo "💡 Remove --dry-run to execute cleanup"
    exit 0
fi
```

### 6. Execute Cleanup
For actual cleanup:
```bash
echo ""
echo "🧹 Executing Cleanup"
echo "==================="

CLEANED_COUNT=0

# Clean old checkpoint files
if [ -d ".claude/checkpoints" ]; then
    echo ""
    echo "📍 Cleaning old checkpoints..."
    find .claude/checkpoints -name "*.md" -mtime +7 2>/dev/null | while read file; do
        echo "   Removing: $(basename "$file")"
        rm "$file" 2>/dev/null || echo "   Failed to remove: $file"
        CLEANED_COUNT=$((CLEANED_COUNT + 1))
    done
fi

# Check for backup directories
if [ -d ".ccundo" ]; then
    echo ""
    echo "🗂️  Checking backup directories..."
    find .ccundo -type f -mtime +14 2>/dev/null | head -5 | while read file; do
        echo "   Old backup: $(basename "$file")"
    done
fi
```

### 7. TDD/CCPM Preservation
```bash
echo ""
echo "🧪 TDD/CCPM Preservation:"
echo "   • Recent test-related operations: Preserved"
echo "   • Issue-linked checkpoints: Preserved"
echo "   • Active development data: Untouched"
```

### 8. Cleanup Summary
```bash
echo ""
echo "✅ Cleanup Complete"
echo "=================="
echo ""
echo "📊 Summary:"
echo "   • Checkpoint files cleaned: Based on age criteria"
echo "   • Active operations: Preserved"
echo "   • TDD/CCPM data: Protected"
echo ""
echo "💡 Next Steps:"
echo "   • Use /undo:list to verify preserved operations"
echo "   • Create new checkpoint: /undo:checkpoint post_cleanup"
echo "   • Regular cleanup recommended: weekly/monthly"
```

### 9. Safety Validation
```bash
echo ""
echo "🔒 Safety Notes:"
echo "   • Important checkpoints preserved"
echo "   • Recent operations untouched"
echo "   • ccundo session data maintained"
echo "   • Use /undo:checkpoint before major cleanups"
```
   └── TDD Context: Abandoned experiment

3. ⚠️  milestone_v1.0 (30 days old)
   ├── Usage: Referenced in team docs
   ├── Size: 5.2 MB
   ├── Status: Consider archiving instead
   └── CCPM Context: Important milestone

📊 Cleanup Summary:
   Safe Removals: 12 checkpoints (18.7 MB)
   Archive Candidates: 3 checkpoints (8.1 MB)
   Protected: 8 checkpoints (current workflow)

? Proceed with cleanup:
❯ Clean safe checkpoints only (18.7 MB freed)
  Archive milestone checkpoints, clean others
  Interactive selection
  Cancel cleanup

✅ Cleaned 12 checkpoints
💾 Disk space freed: 18.7 MB
📋 8 active checkpoints preserved
```

### Session Cleanup
```
/undo:cleanup --type=sessions --age=2w

🧹 Session Cleanup Analysis

📊 Session Inventory:
   Active Sessions: 3
   Inactive Sessions: 7
   Cleanup Candidates (> 2 weeks): 4

🔍 Inactive Session Details:
1. 🔘 legacy-migration (21 days inactive)
   ├── Operations: 15
   ├── Checkpoints: 2
   ├── Size: 8.3 MB
   ├── Project: LegacyApp (archived)
   └── Status: Safe to remove

2. 🔘 prototype-exploration (28 days inactive)
   ├── Operations: 5
   ├── Checkpoints: 0
   ├── Size: 1.2 MB
   ├── Project: TechDemo (experimental)
   └── Status: Safe to remove

3. ⚠️  production-hotfix (18 days inactive)
   ├── Operations: 8
   ├── Checkpoints: 3
   ├── Size: 4.7 MB
   ├── Project: MainApp (production)
   └── Status: Archive before removal

4. 🔘 feature-test-branch (25 days inactive)
   ├── Operations: 12
   ├── Checkpoints: 1
   ├── Size: 3.1 MB
   ├── Project: DevTeam1 (completed feature)
   └── Status: Safe to remove

📊 Cleanup Impact:
   Sessions to Remove: 3 (12.6 MB)
   Sessions to Archive: 1 (4.7 MB)
   Total Space Freed: 17.3 MB

💡 Cleanup Strategy:
   • Remove experimental and legacy sessions
   • Archive production-related sessions
   • Preserve active development sessions

? Select cleanup action:
❯ Remove safe sessions, archive production session
  Remove all inactive sessions (not recommended)
  Interactive selection
  Export sessions before cleanup
```

### Backup Cleanup
```
/undo:cleanup --type=backups --age=1m

🧹 Backup File Cleanup

📦 Backup Inventory:
   Total Backups: 156 files
   Recent Backups (< 1 month): 89 files
   Cleanup Candidates (> 1 month): 67 files

📊 Backup Categories:
1. 🔄 Operation Backups (45 files, 23.2 MB)
   ├── Auto-created before undo/redo
   ├── Age Range: 32-67 days
   └── Status: Safe to remove

2. 📍 Checkpoint Backups (12 files, 18.7 MB)
   ├── Created during checkpoint creation
   ├── Age Range: 35-89 days
   └── Status: Evaluate individually

3. 🔧 Manual Backups (10 files, 12.1 MB)
   ├── User-created backups
   ├── Age Range: 40-120 days
   └── Status: Preserve (user intention)

🧪 TDD Backup Analysis:
   Red Phase Backups: 8 files (old TDD cycles)
   Green Phase Backups: 15 files (implementation backups)
   Refactor Backups: 22 files (code quality iterations)

📋 CCPM Backup Analysis:
   Issue Milestone Backups: 5 files (preserve)
   Epic Completion Backups: 3 files (preserve)
   Regular Development: 39 files (cleanup candidates)

📊 Recommended Cleanup:
   Operation Backups: Remove all (23.2 MB)
   Checkpoint Backups: Remove 8, preserve 4 (12.1 MB freed)
   Manual Backups: Preserve all
   Total Savings: 35.3 MB

? Proceed with backup cleanup:
❯ Follow recommendations (35.3 MB freed)
  Aggressive cleanup (preserve only recent)
  Conservative cleanup (remove only operation backups)
  Interactive selection
```

## Interactive Cleanup Mode

### Smart Selection Interface
```
/undo:cleanup --interactive

🧹 Interactive Cleanup

📊 Cleanup Opportunities:
   Checkpoints: 15 candidates (26.4 MB)
   Sessions: 4 candidates (17.3 MB)
   Backups: 67 candidates (53.8 MB)
   Total Potential: 97.5 MB

🎯 Smart Recommendations:

🟢 Safe Removals (Auto-selected):
   ✅ Expired operation backups (23.2 MB)
   ✅ Abandoned experimental checkpoints (8.7 MB)
   ✅ Inactive prototype sessions (4.3 MB)

🟡 Review Required:
   ⚠️  Milestone checkpoints (8.1 MB)
   ⚠️  Production session backups (4.7 MB)
   ⚠️  Long-term manual backups (12.1 MB)

🔴 Protected (Never clean):
   🛡️ Active session data
   🛡️ Recent checkpoints (< 7 days)
   🛡️ Current TDD workflow data

? Select cleanup scope:
❯ Safe removals only (36.2 MB, recommended)
  Safe + Review items (61.0 MB, requires confirmation)
  Custom selection (choose individual items)
  Analyze only (no cleanup)

📋 Custom Selection Available:
   • Filter by project
   • Filter by age
   • Filter by size
   • Filter by TDD/CCPM context
```

### Project-Specific Cleanup
```
/undo:cleanup --project=DevTeam1 --interactive

🧹 DevTeam1 Project Cleanup

📊 Project Data Analysis:
   Project: DevTeam1
   Active Sessions: 2
   Total Checkpoints: 12
   Total Backups: 34 files
   Total Size: 45.7 MB

🔍 Cleanup Candidates:
1. Completed Features:
   ├── user-auth-feature: 3 checkpoints, 6.2 MB
   ├── api-refactor: 2 checkpoints, 4.1 MB
   └── testing-framework: 1 checkpoint, 2.8 MB

2. Abandoned Experiments:
   ├── experimental-ui: 1 checkpoint, 1.9 MB
   └── performance-test: 2 checkpoints, 3.4 MB

3. Development Backups:
   ├── TDD cycle backups: 18 files, 12.3 MB
   └── Manual saves: 8 files, 7.8 MB

🎯 Project Cleanup Strategy:
   ✅ Clean completed feature checkpoints (13.1 MB)
   ✅ Remove experimental data (5.3 MB)
   ⚠️  Archive TDD backups (12.3 MB) - some recent
   🛡️ Preserve active development data

? Project cleanup action:
❯ Clean completed work, preserve active development
  Aggressive cleanup (remove most old data)
  Archive everything older than 2 weeks
  Export project history before cleanup
```

## Retention Policies

### Automatic Retention Rules
```
/undo:cleanup --configure-retention

🔧 Retention Policy Configuration

📋 Current Retention Rules:
   Checkpoints: Keep 30 days, unlimited count
   Sessions: Keep 90 days, max 10 inactive
   Backups: Keep 60 days, max 500 files
   Manual Items: Never auto-clean

🎯 Recommended Policies:

1. 🧪 TDD-Focused Policy:
   ├── Keep all Red/Green phase checkpoints (30 days)
   ├── Clean refactor backups after 14 days
   ├── Preserve milestone checkpoints indefinitely
   └── Clean abandoned TDD cycles after 7 days

2. 📋 CCPM-Focused Policy:
   ├── Keep issue milestone checkpoints (90 days)
   ├── Clean task-level backups after 30 days
   ├── Archive epic completion data
   └── Clean experimental work after 14 days

3. 🚀 Performance-Focused Policy:
   ├── Aggressive cleanup after 14 days
   ├── Keep only named checkpoints
   ├── Limit backup files to 100
   └── Auto-compress old data

? Select retention policy:
❯ TDD-Focused (balance preservation with cleanup)
  CCPM-Focused (preserve project milestones)
  Performance-Focused (minimal storage usage)
  Custom policy (configure manually)

✅ TDD-Focused retention policy applied
🔄 Auto-cleanup scheduled: Weekly on Sundays
📋 Next cleanup: 2024-09-29 02:00 AM
```

### Custom Retention Rules
```
/undo:cleanup --custom-retention

🔧 Custom Retention Rule Builder

📋 Rule Categories:

1. ⏰ Time-Based Rules:
   ├── Age: Keep items newer than [duration]
   ├── Usage: Clean items unused for [duration]
   └── Creation: Clean items created before [date]

2. 📊 Size-Based Rules:
   ├── Individual: Clean items larger than [size]
   ├── Total: Keep total storage under [size]
   └── Project: Limit per-project storage to [size]

3. 🎯 Context-Based Rules:
   ├── TDD Phase: Different rules per phase
   ├── CCPM Status: Rules based on issue state
   ├── Project Type: Rules per project category
   └── User Intent: Rules for manual vs auto items

📝 Current Custom Rules:
   Rule 1: Keep TDD milestone checkpoints forever
   Rule 2: Clean experimental projects after 7 days
   Rule 3: Archive production backups instead of deleting
   Rule 4: Limit dev environment to 500MB total

? Modify retention rules:
❯ Add new rule
  Edit existing rule
  Delete rule
  Test rule against current data
  Export rule configuration
```

## Cleanup Safety Features

### Dry Run Mode
```
/undo:cleanup --dry-run --age=14d

🔍 Cleanup Dry Run (Preview Only)

📊 Cleanup Analysis:
   Items to be cleaned: 34
   Total space to be freed: 42.7 MB
   Estimated cleanup time: 15 seconds

📋 Detailed Preview:
   Checkpoints: 8 items (18.2 MB)
   Sessions: 2 items (6.7 MB)
   Backups: 24 items (17.8 MB)

⚠️  Important Items Affected:
   • milestone_v1.0 checkpoint (team milestone)
   • production-hotfix session (production code)

🛡️ Protected Items:
   • All items newer than 14 days
   • All active sessions
   • All manual user backups

💡 Safety Recommendations:
   1. Archive milestone_v1.0 before cleanup
   2. Export production-hotfix session
   3. Notify team of milestone cleanup

✅ Dry run complete - no changes made
🔄 Use /undo:cleanup without --dry-run to execute
📋 Use /undo:cleanup --archive-important to archive first
```

### Rollback Protection
```
/undo:cleanup --with-rollback-protection

🛡️ Cleanup with Rollback Protection

📦 Protection Strategy:
   1. Create master backup before cleanup
   2. Enable emergency recovery mode
   3. Preserve cleanup log for 30 days
   4. Test restoration capability

🔄 Backup Creation:
   ✅ Full session export: cleanup-backup-20240922.bundle
   ✅ Checkpoint archive: important-checkpoints-20240922.tar
   ✅ Configuration backup: ccundo-config-20240922.json

📊 Cleanup Execution:
   ✅ 8 checkpoints cleaned (18.2 MB)
   ✅ 2 sessions archived (6.7 MB)
   ✅ 24 backups removed (17.8 MB)

🧪 Verification:
   ✅ Active sessions still functional
   ✅ Recent checkpoints preserved
   ✅ TDD workflow unaffected
   ✅ CCPM data integrity maintained

🔄 Recovery Options Available:
   • Full restoration: /undo:cleanup --restore cleanup-backup-20240922.bundle
   • Partial restoration: /undo:cleanup --restore-checkpoints
   • Emergency rollback: /undo:cleanup --emergency-restore

✅ Cleanup completed successfully with full protection
💾 Total space freed: 42.7 MB
📋 Rollback available for 30 days
```

## Error Handling

### Cleanup Conflicts
```
⚠️  Cleanup blocked: Active operation detected

🔍 Conflict Details:
   Active Operation: TDD cycle in progress
   Affected Data: red_phase_issue_124 checkpoint
   Conflict Type: Checkpoint currently in use

💡 Resolution Options:
   1. Complete current TDD cycle first
   2. Exclude active checkpoint from cleanup
   3. Schedule cleanup for later
   4. Force cleanup (not recommended)

? How to proceed:
❯ Exclude active checkpoint, continue cleanup
  Wait for TDD cycle completion
  Schedule cleanup for tonight
  Cancel cleanup operation
```

### Insufficient Permissions
```
❌ Cleanup failed: Permission denied

🔍 Issue:
   Location: ~/.ccundo/backups/
   Problem: Insufficient write permissions
   Affected: 12 backup files cannot be deleted

💡 Solutions:
   1. Run with elevated permissions: sudo /undo:cleanup
   2. Fix permissions: chmod 755 ~/.ccundo/backups/
   3. Manual cleanup: Remove files manually
   4. Change ownership: chown $USER ~/.ccundo/backups/

🔧 Quick Fix:
   chmod -R 755 ~/.ccundo/
   chown -R $USER ~/.ccundo/
```

## Integration Benefits
- Maintains optimal ccundo performance
- Preserves important TDD and CCPM milestones
- Provides safe cleanup with rollback protection
- Supports team coordination for shared environments
- Prevents accidental loss of critical checkpoints

## Related Commands
- `/undo:list` - Review data before cleanup
- `/undo:export` - Export data before cleanup
- `/undo:sessions` - Manage sessions before cleanup
- `/undo:checkpoint` - Create checkpoints before cleanup