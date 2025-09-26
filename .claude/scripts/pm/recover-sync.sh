#!/bin/bash

# Recovery script for partial epic sync operations

epic_name="$1"

if [ -z "$epic_name" ]; then
  echo "❌ Please specify an epic name"
  echo "Usage: recover-sync.sh <epic-name>"
  exit 1
fi

echo "🔍 Analyzing sync state for epic: $epic_name"
echo "============================================"
echo ""

# Check epic exists
epic_dir=".claude/epics/$epic_name"
if [ ! -d "$epic_dir" ]; then
  # Check archived
  epic_dir=".claude/epics/archived/$epic_name"
  if [ ! -d "$epic_dir" ]; then
    echo "❌ Epic not found: $epic_name"
    exit 1
  else
    echo "⚠️ Epic is archived - cannot recover sync"
    exit 1
  fi
fi

# Analyze current state
synced=0
total=0
failed_tasks=()

echo "📊 Task Sync Status:"
for task_file in "$epic_dir"/[0-9]*.md; do
  [ -f "$task_file" ] || continue
  ((total++))

  task_num=$(basename "$task_file" .md)
  task_name=$(grep "^name:" "$task_file" | sed 's/^name: *//' || echo "Unknown")

  if grep -q "github:" "$task_file"; then
    github_url=$(grep "github:" "$task_file" | sed 's/^github: *//')
    issue_num=$(echo "$github_url" | grep -oE '[0-9]+$')
    echo "  ✅ Task $task_num: $task_name → Issue #$issue_num"
    ((synced++))
  else
    echo "  ❌ Task $task_num: $task_name (not synced)"
    failed_tasks+=("$task_file")
  fi
done

echo ""
echo "📈 Summary:"
echo "  Total tasks: $total"
echo "  Synced: $synced"
echo "  Failed: $((total - synced))"

if [ $synced -eq $total ]; then
  echo ""
  echo "✅ Epic fully synced - no recovery needed"
  exit 0
fi

if [ ${#failed_tasks[@]} -eq 0 ]; then
  echo ""
  echo "✅ No failed tasks found"
  exit 0
fi

echo ""
echo "🔧 Recovery Plan:"
echo "=================="

# Check GitHub authentication
if ! gh auth status &>/dev/null; then
  echo "❌ GitHub authentication required"
  echo "   Run: gh auth login"
  exit 1
fi

# Get repo info for URL construction
if ! repo=$(gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null); then
  echo "❌ Cannot determine GitHub repository"
  echo "   Ensure you're in a repository with GitHub remote"
  exit 1
fi

# Get epic issue number for parent linking
epic_file="$epic_dir/epic.md"
epic_github=$(grep "github:" "$epic_file" | sed 's/^github: *//')
epic_issue_num=$(echo "$epic_github" | grep -oE '[0-9]+$')

echo "🎯 Target repository: $repo"
echo "🎯 Parent epic: #$epic_issue_num"
echo ""

# Create failed tasks
echo "🚀 Creating missing GitHub issues..."
for task_file in "${failed_tasks[@]}"; do
  task_num=$(basename "$task_file" .md)
  task_name=$(grep "^name:" "$task_file" | sed 's/^name: *//' || echo "Task $task_num")

  echo "  Creating issue for task $task_num..."

  # Strip frontmatter for issue body
  sed '1,/^---$/d; 1,/^---$/d' "$task_file" > /tmp/task-body.md

  # Create issue (with fallback for labels)
  if issue_url=$(gh issue create --title "$task_name" --body-file /tmp/task-body.md --label "task,epic:$epic_name" 2>/dev/null); then
    issue_num=$(echo "$issue_url" | grep -oE '[0-9]+$')
    echo "    ✅ Created issue #$issue_num"

    # Update task file with GitHub URL
    github_url="https://github.com/$repo/issues/$issue_num"
    current_date=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

    # Update frontmatter
    sed -i "/^github:/c\\github: $github_url" "$task_file"
    sed -i "/^updated:/c\\updated: $current_date" "$task_file"

    echo "    ✅ Updated $task_file with GitHub URL"
  else
    # Try without labels
    if issue_url=$(gh issue create --title "$task_name" --body-file /tmp/task-body.md 2>/dev/null); then
      issue_num=$(echo "$issue_url" | grep -oE '[0-9]+$')
      echo "    ✅ Created issue #$issue_num (without labels)"

      # Update task file
      github_url="https://github.com/$repo/issues/$issue_num"
      current_date=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

      sed -i "/^github:/c\\github: $github_url" "$task_file"
      sed -i "/^updated:/c\\updated: $current_date" "$task_file"

      echo "    ✅ Updated $task_file with GitHub URL"
    else
      echo "    ❌ Failed to create issue for task $task_num"
    fi
  fi
done

# Clean up
rm -f /tmp/task-body.md

echo ""
echo "🎉 Recovery Complete!"
echo "===================="

# Final status check
synced_after=0
for task_file in "$epic_dir"/[0-9]*.md; do
  [ -f "$task_file" ] || continue
  if grep -q "github:" "$task_file"; then
    ((synced_after++))
  fi
done

echo "📊 Final Status:"
echo "  Total tasks: $total"
echo "  Synced: $synced_after"
echo "  Success rate: $((synced_after * 100 / total))%"

if [ $synced_after -eq $total ]; then
  echo ""
  echo "✅ All tasks successfully synced to GitHub!"
  echo "🔗 View epic: $epic_github"
else
  echo ""
  echo "⚠️ Some tasks still not synced - manual intervention may be needed"
fi