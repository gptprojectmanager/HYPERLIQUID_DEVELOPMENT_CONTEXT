---
allowed-tools: Bash, Read, Write, LS, Task
---

# Generate PRP

Generate a Product Requirements Prompt (PRP) from existing project documentation and context.

## Usage

```
/pm:generate-prp <project_name>
```

## Quick Check

```bash
# Verify project context exists
test -d .claude/epics || echo "❌ No epics found. Run: /pm:init"

# Check for project documentation
find . -name "*.md" -o -name "README*" | head -5
```

If no documentation found: "❌ No project documentation found. Create project README or documentation first"

## Instructions

### 0. Validate Environment

```bash
# Check if we're in a git repository
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  echo "❌ ERROR: Not in a git repository"
  echo "Initialize git first: git init"
  exit 1
fi

# Check project name parameter
if [ -z "$1" ]; then
  echo "❌ ERROR: Project name required"
  echo "Usage: /pm:generate-prp <project_name>"
  exit 1
fi

project_name="$1"
```

### 1. Gather Project Context

```bash
# Create context directory
mkdir -p .claude/context/prp-generation

# Collect project files
echo "📊 Analyzing project structure..."

# Get project README if exists
if [ -f "README.md" ]; then
  cp "README.md" .claude/context/prp-generation/
elif [ -f "readme.md" ]; then
  cp "readme.md" .claude/context/prp-generation/
fi

# Get package.json or similar config files
for config_file in package.json requirements.txt Cargo.toml pom.xml; do
  [ -f "$config_file" ] && cp "$config_file" .claude/context/prp-generation/
done

# Get existing epics summary
if [ -d ".claude/epics" ]; then
  ls .claude/epics/*/epic.md 2>/dev/null | while read epic_file; do
    epic_name=$(basename $(dirname "$epic_file"))
    echo "## Epic: $epic_name" >> .claude/context/prp-generation/existing-epics.md
    grep "^## Description" -A 3 "$epic_file" >> .claude/context/prp-generation/existing-epics.md
    echo "" >> .claude/context/prp-generation/existing-epics.md
  done
fi
```

### 2. Analyze Codebase Structure

```bash
# Generate codebase overview
echo "📁 Generating codebase overview..."

# Get directory tree (limited depth)
tree -L 3 -I 'node_modules|.git|__pycache__|.venv|venv|target|build|dist' > .claude/context/prp-generation/directory-structure.txt 2>/dev/null || {
  find . -type d -name 'node_modules' -prune -o -name '.git' -prune -o -name '__pycache__' -prune -o -type d -print | head -20 > .claude/context/prp-generation/directory-structure.txt
}

# Count files by type
echo "📋 File analysis:" > .claude/context/prp-generation/file-analysis.txt
for ext in js ts py java go rs cpp c; do
  count=$(find . -name "*.$ext" | wc -l)
  [ $count -gt 0 ] && echo "$ext files: $count" >> .claude/context/prp-generation/file-analysis.txt
done
```

### 3. Extract Business Context

```bash
# Look for business requirements in common files
echo "💼 Extracting business context..."

# Search for key business terms
grep -r -i "requirement\|feature\|user story\|acceptance criteria\|business rule" \
  --include="*.md" --include="*.txt" --include="*.doc" . 2>/dev/null | \
  head -10 > .claude/context/prp-generation/business-context.txt

# Extract any existing user stories or features
grep -r -i "as a\|user can\|feature:\|story:" \
  --include="*.md" --include="*.txt" . 2>/dev/null | \
  head -10 >> .claude/context/prp-generation/business-context.txt
```

### 4. Generate PRP Document

Use Task tool to analyze gathered context and generate comprehensive PRP:

```yaml
Task:
  description: 'Generate Product Requirements Prompt for $project_name'
  subagent_type: 'context-engineer'
  prompt: |
    Generate a comprehensive Product Requirements Prompt (PRP) for project: $project_name

    Analyze the following collected context:
    - Project documentation in .claude/context/prp-generation/
    - Codebase structure and file analysis
    - Existing epics and business context
    - Current development state

    Create a PRP that includes:
    1. Project Overview & Vision
    2. Target Users & Use Cases
    3. Core Features & Functionality
    4. Technical Requirements
    5. Success Criteria
    6. Development Priorities
    7. Integration Points
    8. Quality Standards

    Format as markdown following CCPM PRD structure.
    Focus on actionable requirements that can be decomposed into epics.

    Save result to: .claude/context/$project_name-prp.md
```

### 5. Validate Generated PRP

```bash
# Check if PRP was generated successfully
prp_file=".claude/context/$project_name-prp.md"

if [ ! -f "$prp_file" ]; then
  echo "❌ PRP generation failed"
  exit 1
fi

# Basic validation checks
if [ $(wc -l < "$prp_file") -lt 50 ]; then
  echo "⚠️ Generated PRP seems too short (< 50 lines)"
  echo "Consider providing more project context"
fi

# Check for required sections
required_sections=("Overview" "Features" "Requirements" "Success Criteria")
for section in "${required_sections[@]}"; do
  if ! grep -qi "$section" "$prp_file"; then
    echo "⚠️ Missing section: $section"
  fi
done
```

### 6. Output

```
✅ PRP Generated: $project_name
  📄 Location: .claude/context/$project_name-prp.md
  📊 Analysis: .claude/context/prp-generation/
  🔍 Context files processed: {count}
  📏 PRP size: {lines} lines

Next steps:
  - Review PRP: cat .claude/context/$project_name-prp.md
  - Execute PRP: /pm:execute-prp $project_name
  - Create epic: /pm:prd-parse $project_name
```

## Error Handling

```bash
# Clean up on failure
cleanup_on_error() {
  echo "🧹 Cleaning up temporary files..."
  rm -rf .claude/context/prp-generation
}

# Set trap for cleanup
trap cleanup_on_error ERR
```

## Important Notes

- PRP generation requires existing project context
- Generated PRP should be reviewed and refined before execution
- Context quality directly impacts PRP quality
- Use descriptive project names for better organization
