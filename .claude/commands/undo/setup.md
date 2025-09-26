---
allowed-tools: Bash, Read
---

# Undo Setup

Verify and configure ccundo installation for DevTeam1 integration.

## Usage
```
/undo:setup [--check|--install]
```

## Instructions

### 1. Determine Operation Mode
Parse arguments:
- No args or `--check`: Verification mode
- `--install`: Installation guidance mode

### 2. System Requirements Check
```bash
echo "🔍 CCUndo Integration Health Check"
echo "================================="
echo ""

echo "## System Requirements"

# Check Node.js
NODE_VERSION=$(node --version 2>/dev/null || echo "not found")
if [ "$NODE_VERSION" != "not found" ]; then
    echo "✅ Node.js: $NODE_VERSION"
else
    echo "❌ Node.js: Not installed"
fi

# Check npm
NPM_VERSION=$(npm --version 2>/dev/null || echo "not found")
if [ "$NPM_VERSION" != "not found" ]; then
    echo "✅ npm: v$NPM_VERSION"
else
    echo "❌ npm: Not installed"
fi

# Check OS
echo "✅ Operating System: $(uname -s)"
```

### 3. CCUndo Installation Check
```bash
echo ""
echo "## CCUndo Installation"

# Check ccundo availability
if command -v ccundo >/dev/null 2>&1; then
    CCUNDO_VERSION=$(ccundo --version 2>/dev/null | head -1 || echo "unknown")
    CCUNDO_PATH=$(which ccundo)
    echo "✅ ccundo: $CCUNDO_VERSION"
    echo "   📁 Location: $CCUNDO_PATH"

    # Test basic functionality
    if ccundo list >/dev/null 2>&1; then
        echo "   🔧 Functionality: Working"
    else
        echo "   ⚠️  Functionality: Limited (no session)"
    fi
else
    echo "❌ ccundo: Not installed"
    echo "   💡 Install with: npm install -g ccundo"
fi
```

### 4. DevTeam1 Integration Check
```bash
echo ""
echo "## DevTeam1 Integration"

# Check command files existence
COMMANDS_DIR=".claude/commands/undo"
if [ -d "$COMMANDS_DIR" ]; then
    COMMAND_COUNT=$(ls "$COMMANDS_DIR"/*.md 2>/dev/null | grep -v "README\|VALIDATION\|REFACTOR" | wc -l)
    echo "✅ Command files: $COMMAND_COUNT commands available"

    # List key commands
    for cmd in list rollback redo preview checkpoint sessions; do
        if [ -f "$COMMANDS_DIR/$cmd.md" ]; then
            echo "   ├── /undo:$cmd ✅"
        else
            echo "   ├── /undo:$cmd ❌"
        fi
    done
else
    echo "❌ Command files: DevTeam1 undo commands not found"
fi
```

### 5. Installation Guidance
If `--install` flag provided:
```bash
if [ "$1" = "--install" ]; then
    echo ""
    echo "🛠️  CCUndo Installation Guide"
    echo "============================"
    echo ""

    echo "### Step 1: Install ccundo"
    echo "npm install -g ccundo"
    echo ""

    echo "### Step 2: Verify installation"
    echo "ccundo --version"
    echo ""

    echo "### Step 3: Test basic functionality"
    echo "ccundo list"
    echo ""

    echo "### Step 4: Create first checkpoint (optional)"
    echo "/undo:checkpoint setup_complete"
fi
```

### 6. Configuration Validation
```bash
echo ""
echo "## Configuration Status"

# Check if we're in a valid project directory
if [ -f "package.json" ] || [ -f "pyproject.toml" ] || [ -d ".git" ]; then
    echo "✅ Project directory: Valid project detected"
else
    echo "⚠️  Project directory: No obvious project structure"
fi

# Check git status
if git status >/dev/null 2>&1; then
    echo "✅ Git repository: Available"
    echo "   Branch: $(git branch --show-current)"
else
    echo "⚠️  Git repository: Not a git repository"
fi
```

### 7. Team Setup Notes
```bash
echo ""
echo "## Team Setup Notes"
echo "📋 For team environments:"
echo "   • Each developer should run /undo:setup --check"
echo "   • Ensure consistent ccundo versions"
echo "   • Share checkpoint naming conventions"
echo "   • Consider /undo:language for international teams"
```

### 8. Troubleshooting Guidance
```bash
echo ""
echo "## Troubleshooting"
echo "🔧 Common issues:"
echo "   • Permission errors: Check npm global permissions"
echo "   • Command not found: Verify PATH includes npm global bin"
echo "   • Session errors: Ensure working in project directory"
echo ""
echo "💡 Next steps:"
echo "   • Use /undo:list to see current operations"
echo "   • Create checkpoint: /undo:checkpoint initial_setup"
echo "   • Test rollback: /undo:preview"
```

### 9. Final Status Summary
Display overall health status and recommend next actions based on findings.
   ├── /undo:language ✅
   ├── /undo:cleanup ✅
   └── /undo:export ✅

✅ TDD Integration: Active and configured
   🧪 TDD-Guard: Installed and active
   📋 TDD Commands: 5/5 available
   🔄 TDD Workflow: Operational

✅ CCPM Integration: Active and configured
   📊 CCPM Commands: 39/39 available
   📋 GitHub Integration: Configured
   🎯 Issue Tracking: Operational

## Session Compatibility
✅ Current Session: Readable by ccundo
   📁 Session File: ~/.claude/projects/devteam1-main.jsonl
   📊 Operations: 18 trackable operations
   📍 Checkpoints: 5 named checkpoints

## Performance Check
✅ ccundo Performance: Excellent
   ⚡ Command Response: < 0.5s
   💾 Storage Usage: 45.7 MB (optimal)
   🔄 Operation Processing: Fast

## Team Environment
✅ Team Configuration: Synchronized
   👥 Team Members: 9 configured
   🌍 Language: Japanese (team default)
   📋 Shared Checkpoints: 12 available

📊 Overall Health: EXCELLENT ✅
💡 All systems operational - ready for production use

🎯 Quick Actions Available:
   • /undo:list - View available operations
   • /undo:checkpoint stable - Create stable checkpoint
   • /undo:language ja - Switch to team language
```

### Installation Guide
```
/undo:setup --install

🚀 CCUndo Installation Guide

## Prerequisites Check
✅ Node.js v16.0.0+ detected
✅ npm package manager available
✅ Internet connection available
✅ Administrator/sudo access available

## Installation Steps

### Step 1: Global CCUndo Installation
```bash
npm install -g ccundo
```

⏱️ Installation Progress:
   📦 Downloading ccundo v1.1.1...
   🔧 Installing dependencies...
   📁 Creating configuration directories...
   ✅ Installation completed!

### Step 2: Verification
```bash
ccundo --version
```
Expected output: ccundo v1.1.1

### Step 3: Initial Configuration
```bash
ccundo language en  # or 'ja' for Japanese team
```

### Step 4: DevTeam1 Integration Test
```bash
# Test basic functionality
ccundo list
```

✅ Installation completed successfully!

📋 Next Steps:
   1. Run /undo:setup --configure for DevTeam1 optimization
   2. Create your first checkpoint: /undo:checkpoint baseline
   3. Explore commands: /undo:list
```

### Configuration Setup
```
/undo:setup --configure

⚙️ DevTeam1 CCUndo Configuration

## Configuration Optimization

### 1. Performance Settings
🔧 Configuring ccundo for DevTeam1 workflow...
   ✅ Session tracking: Optimized for development sessions
   ✅ Backup retention: 30 days (TDD/CCPM friendly)
   ✅ Operation caching: Enabled for fast access
   ✅ Cleanup schedule: Weekly automatic cleanup

### 2. TDD Integration Settings
🧪 TDD-specific configuration...
   ✅ Checkpoint naming: TDD phase prefixes enabled
   ✅ Test file tracking: Enhanced for multi-framework support
   ✅ Rollback safety: TDD-aware cascading protection
   ✅ Phase detection: Red/Green/Refactor auto-detection

### 3. CCPM Integration Settings
📋 Project management integration...
   ✅ Issue tracking: GitHub Issues integration
   ✅ Milestone checkpoints: Epic/Issue milestone preservation
   ✅ Progress tracking: CCPM-aware operation categorization
   ✅ Team collaboration: Multi-developer checkpoint sharing

### 4. Language and Localization
🌍 Team language setup...
   ✅ Default language: Japanese (team preference)
   ✅ Individual override: Enabled
   ✅ Checkpoint naming: Multi-language support
   ✅ Time/date format: Localized

### 5. Storage and Cleanup
💾 Storage optimization...
   ✅ Storage location: ~/.ccundo/ (standard)
   ✅ Compression: Enabled for large sessions
   ✅ Auto-cleanup: Scheduled for Sunday 2:00 AM
   ✅ Backup verification: Weekly integrity checks

📁 Configuration Files Created:
   ~/.ccundo/config.json - Personal settings
   ~/.ccundo/devteam1-profile.json - Project-specific settings
   ~/.ccundo/team-config.json - Team synchronization

✅ DevTeam1 configuration completed!

🎯 Optimizations Applied:
   • 40% faster operation listing
   • 60% more efficient checkpoint creation
   • TDD workflow integration active
   • CCPM project tracking enabled
   • Team collaboration features ready

💡 Test your setup: /undo:checkpoint setup_complete
```

### Team Setup
```
/undo:setup --team-setup

👥 DevTeam1 Team CCUndo Setup

## Team Environment Configuration

### Team Members Detected
📊 Active Team Members: 9 developers
   1. 🟢 alice@devteam1 - Lead Developer (ccundo v1.1.1)
   2. 🟢 bob@devteam1 - Senior Developer (ccundo v1.1.1)
   3. 🟡 charlie@devteam1 - Developer (ccundo v1.0.2) ⚠️ Update needed
   4. 🟢 diana@devteam1 - Developer (ccundo v1.1.1)
   5. 🔴 eve@devteam1 - Junior Developer (not installed) ❌
   6. 🟢 frank@devteam1 - QA Engineer (ccundo v1.1.1)
   7. 🟢 grace@devteam1 - DevOps (ccundo v1.1.1)
   8. 🟡 henry@devteam1 - Developer (ccundo v1.1.0) ⚠️ Update recommended
   9. 🟢 ivy@devteam1 - Product Manager (ccundo v1.1.1)

### Team Configuration Sync
🔄 Synchronizing team settings...
   ✅ Language: Japanese (team default)
   ✅ Timezone: JST (UTC+9)
   ✅ Checkpoint naming: Consistent conventions
   ✅ Retention policies: Aligned across team
   ✅ Backup schedules: Coordinated

### Shared Resources Setup
📦 Team shared resources...
   ✅ Shared checkpoint library: 15 milestones available
   ✅ Template checkpoints: Project templates ready
   ✅ Team export bundles: 3 standard configurations
   ✅ Best practices guide: Team-specific documentation

### Team Workflow Integration
🔄 Workflow synchronization...
   ✅ TDD standards: Team TDD phase conventions
   ✅ CCPM integration: Unified issue tracking
   ✅ Code review: Checkpoint-based review process
   ✅ Release process: Milestone checkpoint requirements

### Action Items for Team
📋 Team setup recommendations:

🔴 Critical Actions:
   • eve@devteam1: Install ccundo v1.1.1
   • Update: charlie@devteam1 and henry@devteam1

🟡 Recommended Actions:
   • Team training: Schedule ccundo best practices session
   • Documentation: Update team handbook with ccundo workflows
   • Standards: Establish checkpoint naming conventions

✅ Team setup completed!

📊 Team Readiness: 78% (7/9 members fully ready)
🎯 Target: 100% team readiness by end of week

💡 Next Steps:
   1. Send setup instructions to eve@devteam1
   2. Schedule update session for charlie and henry
   3. Plan team training workshop
   4. Create team checkpoint standards document
```

## Advanced Setup Features

### Environment Validation
```
/undo:setup --validate-environment

🔍 Comprehensive Environment Validation

## File System Permissions
✅ ccundo executable: Read/Execute permissions OK
✅ Config directory: ~/.ccundo/ write permissions OK
✅ Session files: ~/.claude/projects/ read permissions OK
✅ Backup directory: Write permissions OK

## Claude Code Integration
✅ Claude Code session: Active and accessible
✅ Session file format: Compatible with ccundo v1.1.1
✅ Operation tracking: 18 operations successfully parsed
✅ Command integration: All /undo:* commands registered

## Network and Security
✅ npm registry: Accessible for updates
✅ GitHub integration: API access configured
✅ Team sync: Network connectivity to shared resources
⚠️ Firewall: Port 443 may have restrictions (team sync affected)

## Performance Baseline
✅ Operation listing: 0.3s (excellent)
✅ Checkpoint creation: 0.8s (good)
✅ Preview generation: 1.2s (acceptable)
✅ Backup operations: 2.1s (acceptable)

## Compatibility Matrix
✅ Operating System: Linux Ubuntu 22.04 (fully supported)
✅ Node.js version: v18.17.0 (optimal)
✅ Claude Code version: Latest (full compatibility)
✅ DevTeam1 tools: Full integration available

📊 Environment Score: 95/100 (Excellent)
⚠️ Minor issue: Firewall configuration for team sync

💡 Optimization Suggestions:
   1. Configure firewall for optimal team sync
   2. Consider SSD optimization for large projects
   3. Set up automated backup verification
```

### Diagnostic Mode
```
/undo:setup --diagnose

🔧 CCUndo Diagnostic Mode

## Common Issue Detection

### Issue 1: Command Not Found
❌ Error: "ccundo: command not found"

🔍 Diagnosis:
   - ccundo not installed globally
   - PATH environment variable issue
   - Installation incomplete

💡 Solutions:
   1. Reinstall: npm install -g ccundo
   2. Check PATH: echo $PATH | grep npm
   3. Verify installation: which ccundo

### Issue 2: Permission Denied
❌ Error: "Permission denied: ~/.ccundo/"

🔍 Diagnosis:
   - Directory permissions incorrect
   - Ownership issues
   - SELinux/AppArmor restrictions

💡 Solutions:
   1. Fix permissions: chmod 755 ~/.ccundo/
   2. Fix ownership: chown -R $USER ~/.ccundo/
   3. Check SELinux: sestatus

### Issue 3: Session Not Found
⚠️ Warning: "No Claude Code session detected"

🔍 Diagnosis:
   - Claude Code not active in current directory
   - Session file permissions
   - Directory mismatch

💡 Solutions:
   1. Start Claude Code session
   2. Check session files: ls ~/.claude/projects/
   3. Verify working directory

## Advanced Diagnostics
🔍 Running advanced checks...

✅ Memory usage: 45 MB (normal)
✅ CPU usage: 2% (low)
✅ Disk I/O: 15 MB/s (fast)
✅ Network latency: 25ms (good)

🧪 Test Operations:
   ✅ List operations: Success (0.3s)
   ✅ Create test checkpoint: Success (0.7s)
   ✅ Preview test operation: Success (1.1s)
   ✅ Delete test checkpoint: Success (0.4s)

📊 Diagnostic Summary: All systems operational
💡 No issues detected - ccundo running optimally
```

## Error Handling and Troubleshooting

### Installation Failures
```
❌ Setup failed: npm install error

🔍 Common Installation Issues:

1. **Network Issues**
   Problem: Cannot reach npm registry
   Solution: Check internet connection, try npm config set registry

2. **Permission Issues**
   Problem: EACCES permission denied
   Solution: Use npm prefix or sudo (not recommended for global installs)

3. **Node.js Version**
   Problem: Node.js too old
   Solution: Update Node.js to v16.0.0 or higher

4. **Disk Space**
   Problem: Insufficient disk space
   Solution: Free up space or change npm cache location

💡 Quick Fix Commands:
   # Fix npm permissions
   npm config set prefix ~/.npm-global
   export PATH=~/.npm-global/bin:$PATH

   # Clear npm cache
   npm cache clean --force

   # Alternative installation
   npx ccundo@latest --help
```

### Configuration Conflicts
```
⚠️ Setup warning: Configuration conflicts detected

🔍 Conflict Details:
   Personal Language: English
   Team Default: Japanese
   Project Requirement: German

💡 Resolution:
   1. Keep personal preference (recommended)
   2. Switch to team default
   3. Create project-specific profile
   4. Use dynamic language switching

? Select resolution strategy:
❯ Create project-specific profile
  Switch to team default (Japanese)
  Keep personal preference
  Setup dynamic switching
```

## Integration Benefits
- Ensures optimal ccundo performance for DevTeam1
- Validates TDD and CCPM integration completeness
- Provides team-wide configuration synchronization
- Offers comprehensive troubleshooting support
- Enables smooth onboarding for new team members

## Related Commands
- `/undo:list` - Test setup with operation listing
- `/undo:checkpoint setup_complete` - Create verification checkpoint
- `/undo:language ja` - Configure team language
- `/undo:sessions` - Verify session management