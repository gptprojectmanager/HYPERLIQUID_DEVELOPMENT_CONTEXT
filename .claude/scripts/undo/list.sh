#!/bin/bash

# ccundo list with DevTeam1 integration
# Shows operations with TDD/CCPM context awareness

echo "🔄 CCUndo Operations List"
echo "========================="

# Get basic list from ccundo
echo ""
echo "📋 Available Operations:"
ccundo list --all

# Add TDD context if available
echo ""
echo "🧪 TDD Development Context:"
if ccundo list --all | grep -q "test\|spec\|tdd"; then
    echo "✅ TDD operations detected"
    ccundo list --all | grep -E "(test|spec|tdd|red_phase|green_phase)" || echo "No TDD-specific checkpoints found"
else
    echo "ℹ️  No TDD operations in current session"
fi

# Add CCPM context if available
echo ""
echo "📋 CCPM Project Context:"
if ccundo list --all | grep -q "issue\|epic\|pm"; then
    echo "✅ CCPM operations detected"
    ccundo list --all | grep -E "(issue|epic|pm_)" || echo "No CCPM-specific checkpoints found"
else
    echo "ℹ️  No CCPM operations in current session"
fi

echo ""
echo "💡 Use '/undo:rollback' to revert operations"
echo "💡 Use '/undo:preview' to preview changes first"