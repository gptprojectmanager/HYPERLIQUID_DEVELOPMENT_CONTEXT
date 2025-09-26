# Task Completion Workflow

## When Task is Completed

### Code Quality Checks
1. **Python Syntax**: `python -m py_compile [files]` - Validate syntax
2. **Type Checking**: Verify type hints are complete and accurate
3. **Documentation**: Ensure docstrings with Args, Returns, Examples
4. **Code Style**: Follow .editorconfig (4 spaces for Python, 2 for others)

### Testing Requirements
1. **Use test-runner agent** for all test execution
2. **Comprehensive coverage** - test every function
3. **Verbose tests** for debugging capability
4. **Real implementations** - no mocks
5. **Integration tests** where applicable

### File Structure Validation
1. **Frontmatter compliance** - YAML metadata in markdown files
2. **Naming conventions** - kebab-case for files and directories
3. **Directory structure** - follow `.claude/` organization patterns
4. **Template validation** - ensure templates follow established patterns

### Git Operations
1. **Commit frequently** with format: "feat: issue #X - {specific change}"
2. **Real timestamps** - use `date -u +"%Y-%m-%dT%H:%M:%SZ"`
3. **Conventional commits** - follow established patterns
4. **Clean working directory** - no uncommitted changes

### DevTeam1 Integration
1. **Command validation** - ensure commands follow `/namespace:command` pattern
2. **Agent compatibility** - work with existing sub-agent framework
3. **CCPM integration** - maintain workflow compatibility
4. **Template system** - follow markdown frontmatter approach

### Quality Gates
1. **No partial implementation** - complete all features
2. **No code duplication** - reuse existing functions
3. **No resource leaks** - proper cleanup
4. **Backward compatibility** - don't break existing functionality

### Final Validation
1. **Manual testing** of implemented features
2. **Integration testing** with existing systems
3. **Documentation completeness** check
4. **Performance validation** - no degradation of existing workflows