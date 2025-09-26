# Code Style and Conventions

## Python Code Style
- **Type Hints**: Comprehensive type annotations required
- **Docstrings**: Detailed docstrings for all functions with Args, Returns, Raises, Examples
- **Indentation**: 4 spaces (enforced by .editorconfig)
- **Union Types**: Use `Union[int, float]` pattern for flexible numeric types
- **Error Handling**: Explicit exception raising with descriptive messages
- **Module Documentation**: Comprehensive module-level docstrings with usage examples

## Markdown Documentation Style
- **Frontmatter**: YAML frontmatter for metadata (name, status, created, etc.)
- **Structure**: Consistent heading hierarchy with ## for major sections
- **Commands**: Follow `/namespace:command` pattern (e.g., `/pm:prd-new`)
- **Timestamps**: ISO 8601 format with real system datetime
- **File Naming**: kebab-case for consistency

## File Organization
- **Templates**: Use `.claude/templates/` for reusable templates
- **Commands**: Structured in `.claude/commands/[namespace]/` directories
- **Scripts**: Shell implementations in `.claude/scripts/[namespace]/`
- **Data**: Structured data in frontmatter for machine processing

## Development Rules (Absolute)
- NO PARTIAL IMPLEMENTATION
- NO CODE DUPLICATION - check existing codebase first
- IMPLEMENT TEST FOR EVERY FUNCTION
- NO INCONSISTENT NAMING - follow existing patterns
- NO OVER-ENGINEERING - prefer simple solutions
- NO RESOURCE LEAKS - proper cleanup required

## Quality Standards
- **Tests**: Verbose tests for debugging, real implementations (no mocks)
- **Coverage**: Comprehensive test coverage required
- **Validation**: Multi-level validation (syntax, unit tests, integration)
- **Documentation**: Complete documentation with examples