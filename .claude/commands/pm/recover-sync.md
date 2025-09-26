---
allowed-tools: Bash
---

# PM Recover Sync

Recover from partial epic sync failures by creating missing GitHub issues.

## Usage
```
/pm:recover-sync <epic-name>
```

## Purpose
When `/pm:epic-sync` fails partially (some tasks synced, others didn't), this command analyzes the current state and creates missing GitHub issues for failed tasks.

## What it does
1. **Analyzes sync state** - Checks which tasks have GitHub URLs vs which don't
2. **Validates environment** - Ensures GitHub authentication and repository setup
3. **Creates missing issues** - Uses same process as epic-sync for failed tasks
4. **Updates task files** - Adds GitHub URLs and timestamps to recovered tasks
5. **Reports results** - Shows before/after sync status

## When to use
- After a failed `/pm:epic-sync` operation
- When GitHub API errors caused partial sync
- When network issues interrupted issue creation
- When you see "❌ Task X not synced" in status

## Example output
```
🔍 Analyzing sync state for epic: my-feature
============================================

📊 Task Sync Status:
  ✅ Task 001: Setup Module → Issue #123
  ❌ Task 002: Implement Core (not synced)
  ❌ Task 003: Add Tests (not synced)

📈 Summary:
  Total tasks: 3
  Synced: 1
  Failed: 2

🔧 Recovery Plan:
==================
🎯 Target repository: myorg/myrepo
🎯 Parent epic: #122

🚀 Creating missing GitHub issues...
  Creating issue for task 002...
    ✅ Created issue #124
    ✅ Updated 002.md with GitHub URL
  Creating issue for task 003...
    ✅ Created issue #125
    ✅ Updated 003.md with GitHub URL

🎉 Recovery Complete!
====================
📊 Final Status:
  Total tasks: 3
  Synced: 3
  Success rate: 100%

✅ All tasks successfully synced to GitHub!
```

## Error handling
- **GitHub auth issues**: Prompts to run `gh auth login`
- **Repository detection**: Validates GitHub remote exists
- **Label failures**: Falls back to creating issues without labels
- **Individual failures**: Continues with remaining tasks

## Prerequisites
- Epic must exist in `.claude/epics/`
- GitHub CLI must be authenticated
- Repository must have GitHub remote configured
- Epic should have been partially synced previously

Run `bash .claude/scripts/pm/recover-sync.sh $ARGUMENTS` using the bash tool and show me the complete output.