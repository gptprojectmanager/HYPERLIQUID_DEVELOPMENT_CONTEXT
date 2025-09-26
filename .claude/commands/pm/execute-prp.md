---
allowed-tools: Bash, Read, Write, LS, Task
---

# Execute PRP

Execute a Product Requirements Prompt (PRP) to create detailed epics and implementation roadmap.

## Usage

```
/pm:execute-prp <project_name> [--mode=<interactive|batch>] [--priority=<high|medium|low>]
```

## Quick Check

```bash
# Verify PRP file exists
test -f .claude/context/$ARGUMENTS-prp.md || echo "❌ PRP not found. Run: /pm:generate-prp $ARGUMENTS"

# Check PRP completeness
grep -c "##" .claude/context/$ARGUMENTS-prp.md
```

If PRP has less than 5 sections: "❌ PRP seems incomplete. Review and regenerate."

## Instructions

### 0. Validate PRP and Environment

```bash
# Check parameters
project_name="$1"
mode="${2:-interactive}"
priority="${3:-medium}"

if [ -z "$project_name" ]; then
  echo "❌ ERROR: Project name required"
  echo "Usage: /pm:execute-prp <project_name> [--mode=<interactive|batch>] [--priority=<high|medium|low>]"
  exit 1
fi

prp_file=".claude/context/$project_name-prp.md"

if [ ! -f "$prp_file" ]; then
  echo "❌ ERROR: PRP file not found: $prp_file"
  echo "Generate PRP first: /pm:generate-prp $project_name"
  exit 1
fi

# Check if project is already initialized
if [ ! -d ".claude/epics" ]; then
  echo "⚠️ Project not initialized. Running /pm:init..."
  /pm:init
fi
```

### 1. Parse PRP Structure

```bash
# Extract key sections from PRP
echo "📖 Parsing PRP structure..."

# Create temporary parsing directory
mkdir -p .claude/context/prp-execution

# Extract main sections
awk '/^## / {
  section = $0
  gsub(/^## /, "", section)
  gsub(/[^a-zA-Z0-9]/, "-", section)
  section = tolower(section)
  file = ".claude/context/prp-execution/" section ".md"
  print "" > file
  next
}
section != "" {
  print >> ".claude/context/prp-execution/" section ".md"
}' "$prp_file"

# List extracted sections
echo "📋 Extracted sections:"
ls .claude/context/prp-execution/*.md 2>/dev/null | while read section_file; do
  section_name=$(basename "$section_file" .md)
  line_count=$(wc -l < "$section_file")
  echo "  • $section_name ($line_count lines)"
done
```

### 2. Generate Epic Decomposition Strategy

Use Task tool to analyze PRP and create epic strategy:

```yaml
Task:
  description: 'Analyze PRP and create epic decomposition strategy for $project_name'
  subagent_type: 'context-engineer'
  prompt: |
    Analyze the Product Requirements Prompt for: $project_name

    PRP sections available in: .claude/context/prp-execution/

    Create an epic decomposition strategy that:
    1. Identifies 3-7 major epics from the PRP
    2. Maps features to epics logically
    3. Determines epic priorities and dependencies
    4. Estimates complexity and effort
    5. Suggests parallel vs sequential execution

    For each proposed epic provide:
    - Epic name (kebab-case)
    - Epic description (2-3 sentences)
    - Key features included
    - Priority level (high/medium/low)
    - Estimated effort (XS/S/M/L/XL)
    - Dependencies on other epics
    - Parallel execution capability

    Output format: JSON with epic details
    Save to: .claude/context/prp-execution/epic-strategy.json
```

### 3. Create Epic Roadmap

```bash
# Parse the epic strategy
strategy_file=".claude/context/prp-execution/epic-strategy.json"

if [ ! -f "$strategy_file" ]; then
  echo "❌ Epic strategy generation failed"
  exit 1
fi

# Extract epic count
epic_count=$(grep -o '"epic_name"' "$strategy_file" | wc -l)
echo "📊 Planned epics: $epic_count"

# Create roadmap visualization
echo "🗓️ Creating execution roadmap..."

cat > .claude/context/prp-execution/roadmap.md << EOF
# $project_name - Epic Roadmap

Generated from PRP: $(date -u +"%Y-%m-%d %H:%M:%S UTC")

## Overview
EOF

# Add epic summary from strategy
if command -v jq >/dev/null 2>&1; then
  jq -r '.epics[] | "### " + .epic_name + " (" + .priority + " priority)" + "\n" + .description + "\n"' "$strategy_file" >> .claude/context/prp-execution/roadmap.md
else
  echo "Note: Install jq for better JSON parsing" >> .claude/context/prp-execution/roadmap.md
fi
```

### 4. Execute Epic Creation

```bash
# Determine execution mode
if [ "$mode" = "interactive" ]; then
  echo "🎯 Interactive Mode: Creating epics with confirmation"

  # Process each epic interactively
  echo "Review epic strategy in: $strategy_file"
  echo ""
  echo "Proceed with epic creation? (y/n)"
  read -r confirmation

  if [ "$confirmation" != "y" ] && [ "$confirmation" != "Y" ]; then
    echo "❌ Epic creation cancelled"
    exit 1
  fi

elif [ "$mode" = "batch" ]; then
  echo "⚡ Batch Mode: Creating all epics automatically"
fi

# Create epics directory structure
mkdir -p .claude/epics

# Process each epic from strategy
if command -v jq >/dev/null 2>&1; then
  jq -r '.epics[] | .epic_name' "$strategy_file" | while read epic_name; do
    echo "📝 Creating epic: $epic_name"

    # Create epic directory
    epic_dir=".claude/epics/$epic_name"
    mkdir -p "$epic_dir"

    # Generate epic.md file using Task
    Task:
      description: "Create epic file for $epic_name"
      subagent_type: "context-engineer"
      prompt: |
        Create a complete epic.md file for: $epic_name

        Use epic details from: $strategy_file
        Use PRP context from: .claude/context/prp-execution/

        Follow CCPM epic.md format:
        - Frontmatter with metadata
        - Description section
        - Acceptance criteria
        - Technical requirements
        - Definition of done

        Save to: $epic_dir/epic.md
  done
else
  echo "⚠️ jq not available - manual epic creation required"
  echo "Epic strategy saved in: $strategy_file"
fi
```

### 5. Generate Implementation Plan

Use Task tool to create detailed implementation plan:

```yaml
Task:
  description: 'Generate implementation plan for $project_name'
  subagent_type: 'context-engineer'
  prompt: |
    Create a comprehensive implementation plan for: $project_name

    Based on:
    - PRP: .claude/context/$project_name-prp.md
    - Epic strategy: .claude/context/prp-execution/epic-strategy.json
    - Created epics in: .claude/epics/

    Generate:
    1. Development timeline with milestones
    2. Resource allocation recommendations
    3. Risk assessment and mitigation
    4. Quality gates and validation points
    5. Delivery schedule by priority

    Include:
    - Recommended team size and skills
    - Technology stack decisions
    - Integration points and dependencies
    - Testing strategy
    - Deployment considerations

    Save comprehensive plan to: .claude/context/$project_name-implementation-plan.md
```

### 6. Create Project Kickoff Package

```bash
# Generate kickoff documentation
echo "📦 Creating project kickoff package..."

kickoff_dir=".claude/context/$project_name-kickoff"
mkdir -p "$kickoff_dir"

# Copy key files to kickoff package
cp "$prp_file" "$kickoff_dir/"
cp ".claude/context/prp-execution/roadmap.md" "$kickoff_dir/"
cp ".claude/context/$project_name-implementation-plan.md" "$kickoff_dir/" 2>/dev/null || echo "Implementation plan not generated"

# Create summary document
cat > "$kickoff_dir/README.md" << EOF
# $project_name - Project Kickoff Package

## Documents
- **PRP**: Original Product Requirements Prompt
- **Roadmap**: Epic breakdown and timeline
- **Implementation Plan**: Detailed execution strategy

## Created Epics
EOF

# List created epics
for epic_dir in .claude/epics/*/; do
  [ -d "$epic_dir" ] && echo "- $(basename "$epic_dir")" >> "$kickoff_dir/README.md"
done

cat >> "$kickoff_dir/README.md" << EOF

## Next Steps
1. Review and approve epic breakdown
2. Decompose epics into tasks: /pm:epic-decompose <epic-name>
3. Sync with GitHub: /pm:epic-sync <epic-name>
4. Start development: /pm:epic-start <epic-name>

Generated: $(date -u +"%Y-%m-%d %H:%M:%S UTC")
EOF
```

### 7. Output

```
✅ PRP Executed: $project_name
  📊 Epics created: {epic_count}
  📋 Mode: $mode
  🎯 Priority: $priority
  📁 Kickoff package: .claude/context/$project_name-kickoff/

🎯 Created Epics:
EOF

# List each epic with priority
for epic_dir in .claude/epics/*/; do
  if [ -d "$epic_dir" ]; then
    epic_name=$(basename "$epic_dir")
    priority=$(grep "^priority:" "$epic_dir/epic.md" 2>/dev/null | sed 's/^priority: *//' || echo "medium")
    echo "  • $epic_name ($priority priority)"
  fi
done

cat << EOF

Next steps:
  - Review epics: /pm:epic-list
  - Decompose first epic: /pm:epic-decompose <epic-name>
  - Sync to GitHub: /pm:epic-sync <epic-name>
  - View implementation plan: cat .claude/context/$project_name-implementation-plan.md
```

## Error Handling

```bash
# Cleanup function for failed execution
cleanup_on_error() {
  echo "🧹 Cleaning up failed execution..."
  rm -rf .claude/context/prp-execution
  echo "⚠️ PRP execution failed. Check logs and retry."
}

# Set error trap
trap cleanup_on_error ERR
```

## Important Notes

- PRP execution creates the foundation for all project development
- Generated epics should be reviewed before task decomposition
- Implementation plan provides strategic guidance for development
- Kickoff package contains all essential project documentation
- Execute in interactive mode for better control and validation
