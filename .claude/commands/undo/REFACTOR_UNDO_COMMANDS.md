# 🔄 CCUndo Commands Refactor Report

## 🎯 CONSIGLIO MANDATORIO

**STOP: Verifica PRIMA di implementare**

Prima di rifare qualsiasi comando CCUndo, ANALIZZA il framework esistente DevTeam1 per capire i pattern corretti. La mia implementazione precedente ha fallito per mancanza di analisi preliminare.

## 🔍 Analisi Framework DevTeam1

### Statistiche Command Patterns
- **Total Commands**: 69
- **With allowed-tools**: 47 (68%)
- **Without allowed-tools**: 22 (32%)
- **Pattern Diversity**: 3 tipi identificati

### Pattern Identificati

#### Pattern 1: Script Execution (Simple)
**Caratteristiche**: 11 righe, front matter, chiamata script
**Esempio**: `/pm:standup`
```markdown
---
allowed-tools: Bash
---

Run `bash .claude/scripts/pm/standup.sh` using a sub-agent and show me the complete output.

- DO NOT truncate.
- DO NOT collapse.
- DO NOT abbreviate.
- Show ALL lines in full.
- DO NOT print any other comments.
```

**Quando usare**: Comandi che hanno logic complessa in script esterni

#### Pattern 2: Instructional (Medium)
**Caratteristiche**: 75-81 righe, front matter, istruzioni step-by-step
**Esempio**: `/pm:issue-edit`
```markdown
---
allowed-tools: Bash, Read, Write, LS
---

# Issue Edit

Edit issue details locally and on GitHub.

## Usage
```
/pm:issue-edit <issue_number>
```

## Instructions

### 1. Get Current Issue State
```bash
gh issue view $ARGUMENTS --json title,body,labels
```
[seguito da step dettagliati]
```

**Quando usare**: Comandi con logic complessa che richiede istruzioni esplicite

#### Pattern 3: Descriptive (Complex)
**Caratteristiche**: 59 righe, no front matter, documentazione e guidance
**Esempio**: `/tdd:spec-to-test`
```markdown
# Specification to Test Command

Convert specifications and requirements into comprehensive test suites.

## Description
Analyzes project specifications, PRDs, and issue requirements...

## Process
1. Load current issue/specification context
2. Parse requirements and acceptance criteria
[...]
```

**Quando usare**: Comandi che guidano Claude attraverso logic complessa senza tools esterni

## ❌ Il Mio Errore Precedente

### Cosa Ho Sbagliato
1. **No Pattern Analysis**: Non ho studiato i comandi esistenti
2. **Over-Documentation**: Creato documentazione invece di istruzioni
3. **Wrong Structure**: Non seguito nessuno dei 3 pattern identificati
4. **No Execution Logic**: Nessuna istruzione eseguibile per Claude

### Esempio Confronto

**Il Mio Comando (SBAGLIATO)**:
```markdown
# Undo List Command

List available checkpoints, operations, and rollback points in the current session.

## Command
`/undo:list [--type=checkpoints|operations|all]`

## Description
Displays a comprehensive list of available rollback points...

[170 righe di documentazione pura]
```

**Pattern Corretto (DOVREBBE ESSERE)**:
```markdown
---
allowed-tools: Bash
---

# Undo List

List available ccundo operations and checkpoints.

## Usage
```
/undo:list [--type=checkpoints|operations|all]
```

## Instructions

### 1. Get Current Operations
```bash
ccundo list
```

### 2. Parse for Context
Analyze output for:
- TDD phase markers (red_phase_, green_phase_)
- CCPM issue references (#123, issue_)
- Named checkpoints vs operations

### 3. Present Organized View
Format output with:
- TDD context section
- CCPM context section
- Available actions
```

## 🛠️ Refactor Strategy

### Fase 1: Analisi Pattern per Comando
Per ogni comando CCUndo, determinare:

1. **Complexity Level**:
   - Simple: Chiamata diretta ccundo → Pattern 1 (Script)
   - Medium: ccundo + logic → Pattern 2 (Instructional)
   - Complex: Multi-step workflow → Pattern 3 (Descriptive)

2. **Tool Requirements**:
   - Solo Bash: allowed-tools: Bash
   - Multiple tools: allowed-tools: Bash, Read, Write
   - No tools: No front matter

3. **Integration Needs**:
   - TDD integration: Detecta fase, context
   - CCPM integration: Parse issue numbers, Epic context
   - Team features: Session sharing, export

### Fase 2: Mapping Commands to Patterns

| Command | Complexity | Pattern | Tools Needed |
|---------|------------|---------|--------------|
| `/undo:list` | Simple | 1 (Script) | Bash |
| `/undo:rollback` | Medium | 2 (Instructional) | Bash |
| `/undo:redo` | Medium | 2 (Instructional) | Bash |
| `/undo:preview` | Simple | 1 (Script) | Bash |
| `/undo:checkpoint` | Medium | 2 (Instructional) | Bash, Read |
| `/undo:sessions` | Medium | 2 (Instructional) | Bash |
| `/undo:language` | Simple | 1 (Script) | Bash |
| `/undo:cleanup` | Complex | 2 (Instructional) | Bash, Read |
| `/undo:export` | Complex | 2 (Instructional) | Bash, Write |
| `/undo:setup` | Complex | 2 (Instructional) | Bash, Read |

### Fase 3: Implementation Guidelines

#### Per Pattern 1 (Script):
1. Crea script in `.claude/scripts/undo/`
2. Comando chiama script con parametri
3. Script gestisce logica ccundo + integration

#### Per Pattern 2 (Instructional):
1. Front matter con tools necessari
2. Sezione Usage chiara
3. Instructions step-by-step con esempi bash
4. Logica TDD/CCPM integration nelle istruzioni

#### Per Pattern 3 (Descriptive):
1. No front matter
2. Documentazione che guida Claude
3. Process steps dettagliati
4. Integration logic descritta nel processo

## 📋 Action Plan

### Pre-Implementation (OBBLIGATORIO)
1. **Analisi Comando Esistente**: Studia almeno 3 comandi per pattern
2. **Determine Pattern**: Scegli pattern 1, 2, o 3 per ogni comando
3. **Plan Tools**: Identifica allowed-tools necessari
4. **Design Integration**: Come TDD/CCPM integration funziona

### Implementation
1. **Start Simple**: Inizia con 3 comandi Pattern 1
2. **Test Early**: Verifica che comandi funzionino
3. **Add Complexity**: Passa a Pattern 2
4. **Validate Integration**: Test TDD/CCPM workflows

### Post-Implementation
1. **User Testing**: Testa ogni comando nel workflow reale
2. **Documentation**: Update README con comandi funzionali
3. **Integration Testing**: Test full TDD+CCPM+CCUndo workflow

## ⚠️ WARNING FLAGS

### Red Flags da Evitare
- ❌ Documentazione > 100 righe senza istruzioni
- ❌ Nessun front matter quando tools necessari
- ❌ Nessuna istruzione eseguibile
- ❌ Pattern inconsistente con DevTeam1 existing commands

### Success Criteria
- ✅ Comando segue uno dei 3 pattern identificati
- ✅ Istruzioni eseguibili chiare per Claude
- ✅ Tool integration funzionale
- ✅ TDD/CCPM context preservation

## 🎯 Conclusion

**La mia implementazione precedente era documentazione, non comandi.**

**Recovery Strategy**:
1. Studia pattern esistenti (DONE in questo report)
2. Map each command to appropriate pattern
3. Implement seguendo DevTeam1 conventions
4. Test and validate integration

**Estimated Time**: 90 minuti (vs 60 originali) perché ora ho framework corretto

**Success Probability**: 95% seguendo questi pattern vs 10% con implementazione precedente

---

**MANDATE**: Non toccare nessun comando senza prima verificare questo framework e determinare il pattern corretto. Failure to follow = repeat mistake.