# Environment Detection and Agent Limitations

## Purpose
Detect environment constraints and provide graceful fallbacks when agents cannot perform certain operations.

## Environment Capability Detection

### File Creation Limitations
Some agent environments cannot create files directly. Detect and handle gracefully:

```markdown
## Environment Check Template
```
ENVIRONMENT CAPABILITY CHECK:
✅ Can read files: [test with Read tool]
❌ Cannot create files: [detected limitation]
🔄 Fallback mode: [provide templates/guidance instead]
```

### Detection Methods

#### 1. File Creation Test
```bash
# Test if agent can create files
test_file="/tmp/agent-test-$(date +%s).txt"
if echo "test" > "$test_file" 2>/dev/null; then
  rm "$test_file"
  echo "✅ File creation: Available"
  export AGENT_CAN_CREATE_FILES=true
else
  echo "❌ File creation: Limited"
  export AGENT_CAN_CREATE_FILES=false
fi
```

#### 2. Command Execution Test
```bash
# Test if agent can execute bash commands
if command -v bash &>/dev/null; then
  echo "✅ Bash execution: Available"
  export AGENT_CAN_EXECUTE_BASH=true
else
  echo "❌ Bash execution: Limited"
  export AGENT_CAN_EXECUTE_BASH=false
fi
```

#### 3. Network Access Test
```bash
# Test if agent can access external services
if curl -s --connect-timeout 5 https://api.github.com/zen &>/dev/null; then
  echo "✅ Network access: Available"
  export AGENT_HAS_NETWORK=true
else
  echo "❌ Network access: Limited"
  export AGENT_HAS_NETWORK=false
fi
```

## Fallback Strategies

### File Creation Fallbacks

#### Template Provision
When agents cannot create files, provide complete templates:

```markdown
## FALLBACK: File Creation Template

Since I cannot create files directly, here are the complete file contents that need to be created:

### File: `test_calculator.py`
```python
import pytest
from calculator.operations import add, subtract, multiply, divide

def test_add_positive_numbers():
    assert add(2, 3) == 5

def test_add_negative_numbers():
    assert add(-1, -2) == -3

# ... complete file content
```

### File: `pytest.ini`
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

IMPLEMENTATION STEPS:
1. Create the directory: `mkdir -p tests`
2. Create test_calculator.py with the content above
3. Create pytest.ini in project root
4. Run tests: `pytest tests/`
```

#### Step-by-Step Guidance
```markdown
## FALLBACK: Step-by-Step Implementation

Since file creation is limited, follow these manual steps:

### Step 1: Create Test Structure
```bash
mkdir -p tests
touch tests/__init__.py
touch tests/test_calculator.py
```

### Step 2: Add Test Content
Open `tests/test_calculator.py` and add:
[provide exact content]

### Step 3: Verify Implementation
```bash
python -m pytest tests/ -v
```

Expected output:
[show expected test output]
```

#### Code Review Mode
```markdown
## FALLBACK: Code Review and Validation

Since I cannot create files, I'll analyze the existing codebase and provide recommendations:

### Analysis of Current Implementation
[detailed analysis of existing code]

### Recommended Changes
1. **File**: `src/calculator.py` **Line 45**
   - Current: `return a + b`
   - Recommended: `return float(a) + float(b)`
   - Reason: Better type handling

2. **File**: `tests/test_basic.py` **New Addition**
   - Add test for edge case: `test_add_zero()`
   - Content: [provide test code]

### Verification Steps
After making changes:
1. Run: `python -m pytest`
2. Check: All tests pass
3. Verify: Code coverage ≥ 95%
```

## Agent Communication Protocols

### Capability Declaration
Every agent should declare capabilities early:

```markdown
AGENT CAPABILITY REPORT:
🔧 Environment: [Sandboxed/Full/Limited]
✅ Can perform: [list of available operations]
❌ Cannot perform: [list of limitations]
🔄 Fallback mode: [how limitations will be handled]
📋 Deliverable format: [files/templates/guidance]
```

### Graceful Degradation Messages
```markdown
## Limited Environment Detected

I'm operating in a restricted environment where direct file creation is not possible.

Instead, I'll provide:
✅ Complete file templates with exact content
✅ Step-by-step implementation instructions
✅ Code review and analysis of existing files
✅ Verification steps to ensure correct implementation

This approach ensures you get comprehensive deliverables while working within environment constraints.
```

### User Guidance Templates
```markdown
## Implementation Required

I've designed the complete solution but need your help with file creation:

### Quick Start (2 minutes)
1. **Copy files**: Use the templates provided below
2. **Run tests**: `npm test` or equivalent
3. **Verify**: Check that all acceptance criteria pass

### Files to Create
[numbered list with complete contents]

### Validation Steps
[specific commands to verify implementation]

All technical decisions have been made - this is just mechanical file creation.
```

## Detection Workflow

### 1. Early Environment Assessment
```bash
detect_environment() {
  echo "🔍 Environment Capability Assessment"
  echo "=================================="

  # Test basic capabilities
  local can_create=false
  local can_execute=false
  local has_network=false

  # File creation test
  if echo "test" > /tmp/capability-test.txt 2>/dev/null; then
    can_create=true
    rm -f /tmp/capability-test.txt
  fi

  # Command execution test
  if bash -c "echo test" &>/dev/null; then
    can_execute=true
  fi

  # Network test
  if curl -s --connect-timeout 3 github.com &>/dev/null; then
    has_network=true
  fi

  # Report capabilities
  echo "File creation: $([ $can_create = true ] && echo "✅" || echo "❌")"
  echo "Command execution: $([ $can_execute = true ] && echo "✅" || echo "❌")"
  echo "Network access: $([ $has_network = true ] && echo "✅" || echo "❌")"

  # Set strategy
  if [ $can_create = true ] && [ $can_execute = true ]; then
    echo "🚀 Strategy: Full implementation mode"
    export AGENT_MODE="full"
  elif [ $can_execute = true ]; then
    echo "📋 Strategy: Template provision mode"
    export AGENT_MODE="templates"
  else
    echo "📖 Strategy: Guidance only mode"
    export AGENT_MODE="guidance"
  fi
}
```

### 2. Adaptive Task Execution
```markdown
## Adaptive Execution Pattern

Based on environment detection, agents should adapt their approach:

### Full Mode (✅ All capabilities)
- Create files directly
- Execute commands
- Provide live testing and validation
- Real-time error detection and fixes

### Template Mode (❌ File creation limited)
- Provide complete file templates
- Include step-by-step instructions
- Offer validation commands
- Enable easy copy-paste implementation

### Guidance Mode (❌ Most capabilities limited)
- Detailed analysis and recommendations
- Code review of existing implementation
- Strategic guidance and best practices
- Manual implementation roadmap
```

### 3. Fallback Communication
```markdown
## User Communication in Limited Environments

When agents detect limitations, they should:

1. **Acknowledge limitations clearly**
2. **Explain alternative approach**
3. **Provide complete deliverables** in alternative format
4. **Ensure user success** despite constraints
5. **Maintain positive tone** - limitations don't reduce value

Example:
"While I can't create files directly in this environment, I've designed the complete implementation. The templates below contain everything needed - just copy them to the right locations and you'll have a fully working solution."
```

## Benefits of Environment Detection

1. **No Failed Tasks**: Graceful degradation instead of failures
2. **Consistent Experience**: Users get value regardless of agent limitations
3. **Clear Expectations**: Upfront communication about what will be delivered
4. **Higher Success Rate**: Templates and guidance often more reliable than direct implementation
5. **User Empowerment**: Users understand exactly what to do next

Remember: Environment limitations are an opportunity to provide even better structured guidance and templates.