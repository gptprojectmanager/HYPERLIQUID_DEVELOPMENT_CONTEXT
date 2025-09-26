# Context Engineering PRP (Product Requirements Prompt) Integration

## Overview

The Context Engineering PRP system integrates with the existing CCPM (Comprehensive Code Project Management) workflow to provide context-optimized AI development capabilities. This integration leverages existing DevTeam1 infrastructure including agents, templates, and validation systems.

## Architecture

### Integration Points

- **PRD Parse Integration**: Enhanced `/pm:prd-parse` command with PRP generation
- **Template System**: Reusable PRP templates in `.claude/templates/prp/`
- **Context Management**: Epic-level context inheritance and compression
- **Validation Loop**: Multi-level validation with automatic rollback

### Key Components

1. **PRP Templates** (`.claude/templates/prp/`)
   - `INITIAL.md` - Initial feature request specification
   - `PRP.md` - Comprehensive Context Engineering template

2. **Context Gathering Engine** (`.claude/scripts/pm/context-gather.sh`)
   - Automated codebase analysis
   - Documentation extraction
   - Confidence scoring and validation

3. **Epic Context Manager** (`.claude/scripts/pm/epic-context-manager.sh`)
   - Context inheritance for epic-level coordination
   - Compression algorithms for memory optimization
   - Dynamic pruning based on relevance and recency

4. **PRD Parse Integration** (`.claude/scripts/pm/prd-parse.sh`)
   - Integrates PRP generation with existing CCPM workflow
   - Maintains backward compatibility with all 38 CCPM commands

## Usage

### Basic PRP Generation

```bash
# Generate PRP from existing PRD
/pm:prd-parse my-feature
```

### Context Management

```bash
# Initialize epic context management
.claude/scripts/pm/epic-context-manager.sh --epic my-feature --operation init

# Compress context for memory optimization
.claude/scripts/pm/epic-context-manager.sh --epic my-feature --operation compress

# Synchronize context across agents
.claude/scripts/pm/epic-context-manager.sh --epic my-feature --operation sync
```

### Context Gathering

```bash
# Gather context for feature development
.claude/scripts/pm/context-gather.sh --feature my-feature --output context.json
```

## Integration with Existing Workflow

The PRP system seamlessly integrates with existing CCPM commands:

1. **Create PRD**: `/pm:prd-new my-feature`
2. **Generate PRP**: `/pm:prd-parse my-feature` (enhanced with PRP generation)
3. **Epic Management**: `/pm:epic-sync my-feature`
4. **Issue Tracking**: `/pm:issue-start <issue-number>`

## Testing

Comprehensive test suites are available for all components:

- `test_prd_parse.sh` - PRD parse integration testing
- `test_prp_integration.sh` - PRP generation validation
- `test_context_gather.sh` - Context gathering engine testing
- `test_epic_context.sh` - Epic context management testing
- `test_validation_loop.sh` - Multi-level validation testing

## Troubleshooting

### Common Issues

**PRP Generation Fails**
- Verify PRD exists and has valid frontmatter
- Check input file permissions and format

**Context Management Issues**
- Ensure epic is properly initialized
- Verify directory permissions for context storage

**Integration Problems**
- Confirm all dependencies are installed (Python 3, bc)
- Check script executable permissions

For detailed troubleshooting, see individual script help outputs using `--help` flag.