#!/bin/bash

# PM Sync - Full bidirectional sync between local and GitHub
# Usage: sync.sh [epic_name]

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Counters for output
updated_files=0
closed_issues=0
updated_issues=0
created_issues=0
conflicts_resolved=0
failures=()

epic_name="$1"

echo -e "${BLUE}🔄 Starting sync...${NC}"

# Check if GitHub CLI is authenticated
if ! gh auth status &>/dev/null; then
    echo -e "${RED}❌ GitHub CLI not authenticated. Run: gh auth login${NC}"
    exit 1
fi

# Check if we're in a git repository
if ! git rev-parse --git-dir &>/dev/null; then
    echo -e "${RED}❌ Not in a git repository${NC}"
    exit 1
fi

# Get current datetime for sync timestamp
current_date=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Create temp directory for sync operations
temp_dir=$(mktemp -d)
trap "rm -rf $temp_dir" EXIT

echo "🔍 Analyzing sync scope..."

# Determine scope
if [ -n "$epic_name" ]; then
    if [ ! -d ".claude/epics/$epic_name" ]; then
        echo -e "${RED}❌ Epic not found: $epic_name${NC}"
        exit 1
    fi
    echo "📋 Syncing epic: $epic_name"
    epic_dirs=(".claude/epics/$epic_name")
else
    echo "📋 Syncing all epics"
    epic_dirs=(.claude/epics/*/)
    epic_dirs=("${epic_dirs[@]%/}")  # Remove trailing slashes
fi

# 1. Pull from GitHub
echo ""
echo -e "${BLUE}📥 Pulling from GitHub...${NC}"

# Get all epic issues
echo "🔍 Fetching epic issues..."
gh issue list --label "epic" --limit 1000 --json number,title,state,body,labels,updatedAt > "$temp_dir/epic_issues.json"

# Get all task issues
echo "🔍 Fetching task issues..."
gh issue list --label "task" --limit 1000 --json number,title,state,body,labels,updatedAt > "$temp_dir/task_issues.json"

# Create helper functions for JSON parsing
parse_github_state() {
    local issue_num="$1"
    local json_file="$2"
    python3 -c "
import json, sys
with open('$json_file', 'r') as f:
    data = json.load(f)
for issue in data:
    if issue['number'] == $issue_num:
        print(issue['state'])
        sys.exit(0)
print('')
"
}

parse_github_updated() {
    local issue_num="$1"
    local json_file="$2"
    python3 -c "
import json, sys
with open('$json_file', 'r') as f:
    data = json.load(f)
for issue in data:
    if issue['number'] == $issue_num:
        print(issue['updatedAt'])
        sys.exit(0)
print('')
"
}

# 2. Update Local from GitHub
echo ""
echo -e "${BLUE}🔄 Updating local files from GitHub...${NC}"

for epic_dir in "${epic_dirs[@]}"; do
    [ -d "$epic_dir" ] || continue

    epic_base=$(basename "$epic_dir")
    echo "📁 Processing epic: $epic_base"

    # Process epic file
    epic_file="$epic_dir/epic.md"
    if [ -f "$epic_file" ]; then
        # Extract GitHub issue number from epic file
        epic_github_url=$(grep '^github:' "$epic_file" 2>/dev/null | sed 's/^github: *//' || echo "")
        if [ -n "$epic_github_url" ]; then
            epic_issue_num=$(echo "$epic_github_url" | grep -o '[0-9]\+$' || echo "")
            if [ -n "$epic_issue_num" ]; then
                # Find corresponding GitHub issue
                github_state=$(parse_github_state "$epic_issue_num" "$temp_dir/epic_issues.json")
                github_updated=$(parse_github_updated "$epic_issue_num" "$temp_dir/epic_issues.json")

                if [ -n "$github_state" ]; then
                    # Get local updated timestamp
                    local_updated=$(grep '^updated:' "$epic_file" 2>/dev/null | sed 's/^updated: *//' || echo "")

                    # Compare timestamps and update if GitHub is newer
                    if [ -n "$github_updated" ] && [ -n "$local_updated" ]; then
                        if [[ "$github_updated" > "$local_updated" ]]; then
                            echo "  📝 Updating epic from GitHub (newer: $github_updated vs $local_updated)"
                            # Update local status to match GitHub
                            local_status=$(grep '^status:' "$epic_file" | sed 's/^status: *//')
                            if [ "$github_state" = "closed" ] && [ "$local_status" != "completed" ]; then
                                sed -i.bak "s/^status: .*/status: completed/" "$epic_file"
                                sed -i.bak "s/^updated: .*/updated: $current_date/" "$epic_file"
                                rm "$epic_file.bak"
                                echo "    ✅ Marked epic as completed"
                                ((updated_files++))
                            elif [ "$github_state" = "open" ] && [ "$local_status" = "completed" ]; then
                                sed -i.bak "s/^status: .*/status: in-progress/" "$epic_file"
                                sed -i.bak "s/^updated: .*/updated: $current_date/" "$epic_file"
                                rm "$epic_file.bak"
                                echo "    ✅ Reopened epic"
                                ((updated_files++))
                            fi
                        fi
                    fi
                else
                    echo "  ⚠️ Epic issue #$epic_issue_num not found on GitHub (may be deleted)"
                fi
            fi
        fi
    fi

    # Process task files
    for task_file in "$epic_dir"/*.md; do
        [ -f "$task_file" ] || continue
        [ "$(basename "$task_file")" != "epic.md" ] || continue
        [ "$(basename "$task_file")" != "github-mapping.md" ] || continue

        # Check if filename is numeric (GitHub issue number)
        task_filename=$(basename "$task_file" .md)
        if [[ "$task_filename" =~ ^[0-9]+$ ]]; then
            # Find corresponding GitHub issue
            github_state=$(parse_github_state "$task_filename" "$temp_dir/task_issues.json")
            github_updated=$(parse_github_updated "$task_filename" "$temp_dir/task_issues.json")

            if [ -n "$github_state" ]; then
                # Get local updated timestamp
                local_updated=$(grep '^updated:' "$task_file" 2>/dev/null | sed 's/^updated: *//' || echo "")
                local_status=$(grep '^status:' "$task_file" | sed 's/^status: *//')

                # Compare timestamps and update if GitHub is newer
                if [ -n "$github_updated" ] && [ -n "$local_updated" ]; then
                    if [[ "$github_updated" > "$local_updated" ]]; then
                        echo "  📝 Updating task #$task_filename from GitHub"
                        if [ "$github_state" = "closed" ] && [ "$local_status" != "closed" ]; then
                            sed -i.bak "s/^status: .*/status: closed/" "$task_file"
                            sed -i.bak "s/^updated: .*/updated: $current_date/" "$task_file"
                            rm "$task_file.bak"
                            echo "    ✅ Closed task #$task_filename"
                            ((closed_issues++))
                            ((updated_files++))
                        elif [ "$github_state" = "open" ] && [ "$local_status" = "closed" ]; then
                            sed -i.bak "s/^status: .*/status: open/" "$task_file"
                            sed -i.bak "s/^updated: .*/updated: $current_date/" "$task_file"
                            rm "$task_file.bak"
                            echo "    ✅ Reopened task #$task_filename"
                            ((updated_files++))
                        fi
                    fi
                fi
            else
                echo "  ⚠️ Task #$task_filename not found on GitHub (may be deleted)"
                # Mark as archived if it has a GitHub URL but issue doesn't exist
                github_url=$(grep '^github:' "$task_file" 2>/dev/null | sed 's/^github: *//' || echo "")
                if [ -n "$github_url" ]; then
                    echo "    📦 Marking as archived (GitHub issue deleted)"
                    sed -i.bak "s/^status: .*/status: archived/" "$task_file"
                    sed -i.bak "s/^updated: .*/updated: $current_date/" "$task_file"
                    rm "$task_file.bak"
                    ((updated_files++))
                fi
            fi
        fi
    done
done

# 3. Push Local to GitHub
echo ""
echo -e "${BLUE}📤 Pushing local changes to GitHub...${NC}"

for epic_dir in "${epic_dirs[@]}"; do
    [ -d "$epic_dir" ] || continue

    epic_base=$(basename "$epic_dir")
    echo "📁 Processing epic: $epic_base"

    # Process task files
    for task_file in "$epic_dir"/*.md; do
        [ -f "$task_file" ] || continue
        [ "$(basename "$task_file")" != "epic.md" ] || continue
        [ "$(basename "$task_file")" != "github-mapping.md" ] || continue

        task_filename=$(basename "$task_file" .md)

        # Check if task has GitHub URL
        github_url=$(grep '^github:' "$task_file" 2>/dev/null | sed 's/^github: *//' || echo "")

        if [ -z "$github_url" ] || [ "$github_url" = "TBD" ]; then
            echo "  📤 Task $task_filename has no GitHub URL - needs sync"
            echo "    💡 Run /pm:epic-sync $epic_base to create missing GitHub issues"
        elif [[ "$task_filename" =~ ^[0-9]+$ ]]; then
            # Check if we need to push changes
            local_updated=$(grep '^updated:' "$task_file" 2>/dev/null | sed 's/^updated: *//' || echo "")
            github_updated=$(parse_github_updated "$task_filename" "$temp_dir/task_issues.json")

            if [ -n "$local_updated" ] && [ -n "$github_updated" ]; then
                if [[ "$local_updated" > "$github_updated" ]]; then
                    echo "  📤 Pushing local changes for task #$task_filename to GitHub"

                    # Extract content without frontmatter for GitHub
                    sed '1,/^---$/d; 1,/^---$/d' "$task_file" > "$temp_dir/task_body.md"

                    # Update GitHub issue
                    if gh issue edit "$task_filename" --body-file "$temp_dir/task_body.md" 2>/dev/null; then
                        echo "    ✅ Updated GitHub issue #$task_filename"
                        ((updated_issues++))
                    else
                        echo "    ❌ Failed to update GitHub issue #$task_filename"
                        failures+=("Task #$task_filename update failed")
                    fi
                fi
            fi
        fi
    done

    # Process epic file
    epic_file="$epic_dir/epic.md"
    if [ -f "$epic_file" ]; then
        github_url=$(grep '^github:' "$epic_file" 2>/dev/null | sed 's/^github: *//' || echo "")
        if [ -n "$github_url" ] && [ "$github_url" != "TBD" ]; then
            epic_issue_num=$(echo "$github_url" | grep -o '[0-9]\+$' || echo "")
            if [ -n "$epic_issue_num" ]; then
                # Check if we need to push changes
                local_updated=$(grep '^updated:' "$epic_file" 2>/dev/null | sed 's/^updated: *//' || echo "")
                github_updated=$(jq -r ".[] | select(.number == $epic_issue_num) | .updatedAt" "$temp_dir/epic_issues.json" 2>/dev/null || echo "")

                if [ -n "$local_updated" ] && [ -n "$github_updated" ]; then
                    if [[ "$local_updated" > "$github_updated" ]]; then
                        echo "  📤 Pushing local changes for epic to GitHub"

                        # Extract content without frontmatter for GitHub
                        sed '1,/^---$/d; 1,/^---$/d' "$epic_file" > "$temp_dir/epic_body.md"

                        # Update GitHub issue
                        if gh issue edit "$epic_issue_num" --body-file "$temp_dir/epic_body.md" 2>/dev/null; then
                            echo "    ✅ Updated GitHub epic #$epic_issue_num"
                            ((updated_issues++))
                        else
                            echo "    ❌ Failed to update GitHub epic #$epic_issue_num"
                            failures+=("Epic #$epic_issue_num update failed")
                        fi
                    fi
                fi
            fi
        fi
    fi
done

# 4. Update Sync Timestamps
echo ""
echo -e "${BLUE}🕒 Updating sync timestamps...${NC}"

for epic_dir in "${epic_dirs[@]}"; do
    [ -d "$epic_dir" ] || continue

    for file in "$epic_dir"/*.md; do
        [ -f "$file" ] || continue

        # Add or update last_sync timestamp
        if grep -q '^last_sync:' "$file"; then
            sed -i.bak "s/^last_sync: .*/last_sync: $current_date/" "$file"
        else
            # Add last_sync after the frontmatter header
            sed -i.bak "/^---$/a\\
last_sync: $current_date" "$file"
        fi
        rm "$file.bak" 2>/dev/null || true
    done
done

# 5. Output Summary
echo ""
echo -e "${GREEN}🔄 Sync Complete${NC}"
echo ""
echo -e "${BLUE}Pulled from GitHub:${NC}"
echo "  Updated: $updated_files files"
echo "  Closed: $closed_issues issues"
echo ""
echo -e "${BLUE}Pushed to GitHub:${NC}"
echo "  Updated: $updated_issues issues"
echo "  Created: $created_issues new issues"
echo ""
echo -e "${BLUE}Conflicts resolved: $conflicts_resolved${NC}"
echo ""

if [ ${#failures[@]} -eq 0 ]; then
    echo -e "${GREEN}✅ All files synced successfully${NC}"
else
    echo -e "${YELLOW}⚠️ Some operations failed:${NC}"
    for failure in "${failures[@]}"; do
        echo "  • $failure"
    done
fi

echo ""
echo -e "${BLUE}💡 Next steps:${NC}"
if [ -n "$epic_name" ]; then
    echo "  • View epic status: /pm:epic-status $epic_name"
    echo "  • Work on tasks: /pm:issue-start <issue-number>"
else
    echo "  • View overall status: /pm:status"
    echo "  • Check individual epics: /pm:epic-list"
fi