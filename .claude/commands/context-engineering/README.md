# Context Engineering Commands

## Overview

Context Engineering in DevTeam1 è **completamente integrato** nel workflow CCPM. Non servono comandi separati - tutto funziona attraverso i comandi CCPM esistenti.

## Main Integration

### `/pm:prd-parse <feature-name>`

Il comando CCPM principale ora include automaticamente:

1. **4-Phase Context Research**:
   - Codebase Analysis - Pattern identification
   - Examples Validation - Check `examples/` folder
   - Documentation Research - Validate external links
   - Technology Stack Analysis - Dependency compatibility

2. **Enhanced Epic Creation**:
   - Context Analysis section con pattern trovati
   - Integration points documentati
   - Project conventions per implementazione
   - Validation commands specifici

## Standalone Research Tool

### `/generate-prp <feature-name>`

**Use case:** Ricerca dedicata standalone per feature complesse che necessitano analisi approfondita prima della creazione epic.

**When to use:**
- Feature molto complesse che richiedono ricerca preliminare
- Quando vuoi analisi dettagliata prima di impegnare team
- Per documenti di ricerca che non richiedono epic immediate

**Output:** Crea file dettagliato in formato PRP con ricerca completa

## Workflow Raccomandato

### Standard (99% dei casi)
```bash
/pm:prd-new feature-name     # Create PRD
/pm:prd-parse feature-name   # Context research + Epic (all-in-one)
/pm:epic-oneshot feature-name # Decompose + GitHub sync
/pm:issue-start 1234         # Parallel agents implementation
```

### Research-Heavy (1% dei casi)
```bash
/pm:prd-new feature-name     # Create PRD
/generate-prp feature-name   # Deep standalone research first
# Review research results, then:
/pm:prd-parse feature-name   # Epic creation (can leverage research)
# Continue with standard workflow
```

## Files Structure

```
.claude/commands/context-engineering/
├── README.md         # This documentation
└── generate-prp.md   # Standalone research tool
```

## Integration Benefits

✅ **Zero Learning Curve** - Uses existing CCPM commands
✅ **Automatic Context** - Built into standard workflow
✅ **No Duplication** - Eliminates need for INITIAL.md files
✅ **Enhanced Quality** - Context-informed epic creation
✅ **Seamless Flow** - Works with all 38 CCPM commands