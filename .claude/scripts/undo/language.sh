#!/bin/bash

# ccundo language configuration
# Manages interface language with team-wide coordination

echo "🌍 CCUndo Language Configuration"
echo "================================"

# Check current language
echo "📋 Current Language Setting:"
CURRENT_LANG=$(ccundo language 2>/dev/null || echo "en (default)")
echo "   Language: $CURRENT_LANG"

echo ""

# If language code provided, set it
if [ -n "$1" ]; then
    LANG_CODE="$1"
    echo "🔄 Setting language to: $LANG_CODE"

    # Set the language
    ccundo language "$LANG_CODE" || echo "⚠️  Language setting failed - ccundo may not support this"

    echo ""
    echo "✅ Language configuration updated"
else
    # Show available languages
    echo "🌍 Available Languages:"
    echo "   en - English (default)"
    echo "   ja - Japanese (日本語)"
    echo "   fr - French (Français)"
    echo "   es - Spanish (Español)"
    echo "   de - German (Deutsch)"

    echo ""
    echo "💡 Usage: /undo:language <code>"
    echo "💡 Example: /undo:language ja"
fi

echo ""
echo "🔧 Configuration Notes:"
echo "   • Language persists across sessions"
echo "   • Affects all ccundo command output"
echo "   • Team coordination recommended"