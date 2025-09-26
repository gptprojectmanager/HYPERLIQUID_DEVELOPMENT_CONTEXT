#!/bin/bash

# ccundo preview with TDD/CCPM context awareness
# Shows what would be undone/redone without executing

echo "🔍 CCUndo Preview Analysis"
echo "========================="

# Check if specific operation provided
if [ -n "$1" ]; then
    OPERATION_ID="$1"
    echo "📋 Previewing specific operation: $OPERATION_ID"
    echo ""

    # Show detailed preview
    ccundo preview "$OPERATION_ID"
else
    echo "📋 Available operations for preview:"
    echo ""

    # List recent operations
    ccundo list | head -10
    echo ""

    # Show preview of most recent operation
    echo "🔍 Preview of most recent operation:"
    ccundo preview
fi

echo ""
echo "🧪 TDD Context Analysis:"
if ccundo list | grep -q "test\|spec"; then
    echo "✅ TDD operations detected - check test impact"
    echo "💡 Consider TDD phase transitions after undo/redo"
else
    echo "ℹ️  No obvious TDD operations in preview"
fi

echo ""
echo "📋 CCPM Context Analysis:"
if ccundo list | grep -q "issue\|epic"; then
    echo "✅ CCPM operations detected - check issue progress impact"
    echo "💡 Consider Epic timeline effects"
else
    echo "ℹ️  No obvious CCPM operations in preview"
fi

echo ""
echo "💡 Use '/undo:rollback <operation_id>' to execute after preview"
echo "💡 Use '/undo:redo <operation_id>' for redo operations"