#!/bin/bash

echo "Generating PRP..."
echo ""

project_name="$1"

# Validate input
if [ -z "$project_name" ]; then
  echo "❌ Please specify a project name"
  echo "Usage: /pm:generate-prp <project_name>"
  echo ""
  echo "Examples:"
  echo "  /pm:generate-prp calculator"
  echo "  /pm:generate-prp web-dashboard"
  echo "  /pm:generate-prp api-service"
  exit 1
fi

# Validate environment
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  echo "❌ ERROR: Not in a git repository"
  echo "Initialize git first: git init"
  exit 1
fi

# Check if project context exists
if [ ! -d ".claude/epics" ] && [ ! -f "README.md" ] && [ ! -f "readme.md" ]; then
  echo "❌ ERROR: No project context found"
  echo "Create a README.md file or run /pm:init first"
  exit 1
fi

# Create context directory
mkdir -p .claude/context/prp-generation

echo "📊 Analyzing project structure..."

# Collect project files
if [ -f "README.md" ]; then
  cp "README.md" .claude/context/prp-generation/
elif [ -f "readme.md" ]; then
  cp "readme.md" .claude/context/prp-generation/
fi

# Get package.json or similar config files
for config_file in package.json requirements.txt Cargo.toml pom.xml setup.py composer.json Gemfile; do
  [ -f "$config_file" ] && cp "$config_file" .claude/context/prp-generation/
done

# Get existing epics summary if available
if [ -d ".claude/epics" ]; then
  echo "## Existing Epics" > .claude/context/prp-generation/existing-epics.md
  echo "" >> .claude/context/prp-generation/existing-epics.md

  for epic_dir in .claude/epics/*/; do
    if [ -d "$epic_dir" ] && [ -f "$epic_dir/epic.md" ]; then
      epic_name=$(basename "$epic_dir")
      echo "### Epic: $epic_name" >> .claude/context/prp-generation/existing-epics.md

      # Extract description if available
      if grep -q "^## Description" "$epic_dir/epic.md"; then
        grep "^## Description" -A 3 "$epic_dir/epic.md" >> .claude/context/prp-generation/existing-epics.md
      fi
      echo "" >> .claude/context/prp-generation/existing-epics.md
    fi
  done
fi

echo "📁 Generating codebase overview..."

# Generate directory structure
if command -v tree >/dev/null 2>&1; then
  tree -L 3 -I 'node_modules|.git|__pycache__|.venv|venv|target|build|dist|.next|coverage' > .claude/context/prp-generation/directory-structure.txt 2>/dev/null
else
  # Fallback if tree is not available
  find . -type d -name 'node_modules' -prune -o -name '.git' -prune -o -name '__pycache__' -prune -o -name '.venv' -prune -o -name 'venv' -prune -o -name 'target' -prune -o -name 'build' -prune -o -name 'dist' -prune -o -type d -print | head -20 > .claude/context/prp-generation/directory-structure.txt
fi

# Count files by type
echo "📋 File analysis:" > .claude/context/prp-generation/file-analysis.txt
echo "" >> .claude/context/prp-generation/file-analysis.txt

file_types_found=0
for ext in js ts jsx tsx py java go rs cpp c php rb cs swift kt dart html css scss sass vue svelte; do
  count=$(find . -name "*.$ext" -not -path "./node_modules/*" -not -path "./.git/*" -not -path "./venv/*" -not -path "./__pycache__/*" 2>/dev/null | wc -l)
  if [ $count -gt 0 ]; then
    echo "$ext files: $count" >> .claude/context/prp-generation/file-analysis.txt
    file_types_found=$((file_types_found + 1))
  fi
done

if [ $file_types_found -eq 0 ]; then
  echo "No code files found" >> .claude/context/prp-generation/file-analysis.txt
fi

echo "💼 Extracting business context..."

# Search for business requirements and features
{
  echo "## Business Context Found"
  echo ""

  # Search for requirements, features, etc.
  if grep -r -i "requirement\|feature\|user story\|acceptance criteria\|business rule" --include="*.md" --include="*.txt" . 2>/dev/null | head -10; then
    echo ""
  fi

  echo "## User Stories and Features"
  echo ""

  # Search for user stories
  if grep -r -i "as a\|user can\|feature:\|story:" --include="*.md" --include="*.txt" . 2>/dev/null | head -10; then
    echo ""
  fi

  echo "## Technical Context"
  echo ""

  # Look for technical documentation
  if find . -name "*.md" -not -path "./.git/*" -exec grep -l -i "architecture\|design\|technical\|api\|database" {} \; 2>/dev/null | head -5; then
    echo "Technical documentation found in above files"
  else
    echo "No technical documentation found"
  fi

} > .claude/context/prp-generation/business-context.txt

# Count context files gathered
context_files=$(ls .claude/context/prp-generation/ 2>/dev/null | wc -l)

echo "📝 Context gathered:"
echo "  • Project files: $(ls .claude/context/prp-generation/ 2>/dev/null | grep -v "\.txt$\|\.md$" | wc -l)"
echo "  • Analysis files: $(ls .claude/context/prp-generation/*.txt 2>/dev/null | wc -l)"
echo "  • Documentation: $(ls .claude/context/prp-generation/*.md 2>/dev/null | wc -l)"

# Check if we have enough context
if [ $context_files -lt 2 ]; then
  echo ""
  echo "⚠️  Warning: Limited context available"
  echo "Consider adding:"
  echo "  • README.md with project description"
  echo "  • Documentation about features and requirements"
  echo "  • Configuration files (package.json, requirements.txt, etc.)"
  echo ""
fi

# Create basic PRP template if no sophisticated analysis is available
prp_file=".claude/context/$project_name-prp.md"

echo "📄 Generating PRP template..."

cat > "$prp_file" << EOF
# Product Requirements Prompt: $project_name

*Generated on: $(date -u +"%Y-%m-%d %H:%M:%S UTC")*

## Project Overview

### Vision
[Define the high-level vision for $project_name]

### Problem Statement
[Describe the problem this project solves]

### Target Users
- [Primary user type]
- [Secondary user type]
- [Admin/operator type]

## Core Features

### Must-Have Features
1. [Core feature 1]
2. [Core feature 2]
3. [Core feature 3]

### Should-Have Features
1. [Important feature 1]
2. [Important feature 2]

### Could-Have Features
1. [Nice-to-have feature 1]
2. [Nice-to-have feature 2]

## Technical Requirements

### Technology Stack
EOF

# Add detected technology context
if [ -f "package.json" ]; then
  echo "- **Frontend/Backend**: Node.js/JavaScript" >> "$prp_file"
elif [ -f "requirements.txt" ] || [ -f "setup.py" ]; then
  echo "- **Backend**: Python" >> "$prp_file"
elif [ -f "Cargo.toml" ]; then
  echo "- **Backend**: Rust" >> "$prp_file"
elif [ -f "pom.xml" ]; then
  echo "- **Backend**: Java" >> "$prp_file"
elif [ -f "Gemfile" ]; then
  echo "- **Backend**: Ruby" >> "$prp_file"
else
  echo "- **Technology**: [To be determined]" >> "$prp_file"
fi

cat >> "$prp_file" << EOF
- **Database**: [Database choice]
- **Deployment**: [Deployment strategy]

### Performance Requirements
- Response time: [target]ms
- Concurrent users: [number]
- Availability: [uptime target]

### Security Requirements
- Authentication: [method]
- Authorization: [RBAC/ABAC/etc]
- Data protection: [encryption, privacy]

## Success Criteria

### User Success Metrics
- [Metric 1]: [target value]
- [Metric 2]: [target value]

### Technical Success Metrics
- [Performance metric]: [target]
- [Quality metric]: [target]

### Business Success Metrics
- [Business goal 1]: [target]
- [Business goal 2]: [target]

## Development Priorities

### Phase 1: Foundation
- Core infrastructure setup
- Basic user management
- Essential features

### Phase 2: Core Features
- Primary feature implementation
- Integration points
- Testing framework

### Phase 3: Enhancement
- Advanced features
- Performance optimization
- User experience improvements

## Integration Points

### External Services
- [Service 1]: [purpose]
- [Service 2]: [purpose]

### APIs
- [Internal API]: [description]
- [External API]: [description]

## Quality Standards

### Code Quality
- Test coverage: 80%+
- Code review: Required
- Documentation: Complete

### User Experience
- Mobile responsive: Yes
- Accessibility: WCAG 2.1 AA
- Performance: [standards]

## Constraints

### Technical Constraints
- [Constraint 1]
- [Constraint 2]

### Business Constraints
- Budget: [amount]
- Timeline: [deadline]
- Resources: [team size]

---

*This PRP was generated from project context. Review and customize before execution.*

## Next Steps

1. Review and refine this PRP
2. Execute PRP: \`/pm:execute-prp $project_name\`
3. Create epics: \`/pm:epic-decompose <epic-name>\`
4. Sync to GitHub: \`/pm:epic-sync <epic-name>\`
EOF

# Validate generated PRP
line_count=$(wc -l < "$prp_file")

echo ""
echo "✅ PRP Generated: $project_name"
echo "  📄 Location: $prp_file"
echo "  📊 Analysis: .claude/context/prp-generation/"
echo "  🔍 Context files processed: $context_files"
echo "  📏 PRP size: $line_count lines"

if [ $line_count -lt 50 ]; then
  echo ""
  echo "⚠️  Generated PRP is a template (< 50 lines)"
  echo "Review and customize before execution:"
  echo "  • Add specific project requirements"
  echo "  • Define detailed features and acceptance criteria"
  echo "  • Specify technical constraints and choices"
fi

echo ""
echo "Next steps:"
echo "  - Review PRP: cat $prp_file"
echo "  - Execute PRP: /pm:execute-prp $project_name"
echo "  - Create epic: /pm:prd-parse $project_name"

# Cleanup on success
cleanup_temp_files() {
  # Keep prp-generation for reference but clean old temp files
  find .claude/context/prp-generation/ -name "*.tmp" -delete 2>/dev/null || true
}

cleanup_temp_files

exit 0