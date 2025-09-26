---
allowed-tools: Bash
---

Run `bash .claude/scripts/undo/language.sh $ARGUMENTS` using a sub-agent and show me the complete output.

- DO NOT truncate.
- DO NOT collapse.
- DO NOT abbreviate.
- Show ALL lines in full.
- DO NOT print any other comments.

5. 🇩🇪 German (de) - Deutsch
   ├── Status: Full support
   ├── Coverage: 100% translations
   └── Maintainer: Community

🔧 Current Setting: English (en)
📁 Config File: ~/.ccundo/config.json
🌐 Team Default: Not configured
```

### Language Selection
```
/undo:language ja

🌍 Switching to Japanese (日本語)

📋 言語設定:
   以前の言語: English (en)
   新しい言語: 日本語 (ja)
   設定ファイル: ~/.ccundo/config.json

✅ 言語変更が完了しました！

🧪 TDD統合テスト:
   ❌ テストが失敗中です (3件)
   ✅ 前回のチェックポイント: red_phase_issue_123
   🔄 推奨アクション: /tdd:greenで実装を続行

📋 CCPM統合:
   📊 現在のイシュー: #123 - ユーザー認証
   💼 進捗: 80%完了
   🎯 次のアクション: 実装フェーズの完了

💡 チーム情報:
   日本語のccundoコマンドは全て日本語で表示されます
   /undo:language enで英語に戻せます
```

### Current Language Status
```
/undo:language

🌍 Language Configuration

🔧 Current Settings:
   User Language: English (en)
   Team Default: Japanese (ja)
   Config Source: User preference overrides team default

📊 Language Usage:
   Personal Preference: English
   Team Standard: Japanese
   Fallback: English (system default)

🌐 Team Configuration:
   Team Members Using ja: 5 developers
   Team Members Using en: 3 developers
   Team Members Using other: 1 developer (de)

🔄 Quick Actions:
   • Switch to team default: /undo:language ja
   • List all languages: /undo:language --list
   • Reset to English: /undo:language --reset

💡 Recommendation:
   Consider switching to team default (Japanese) for better
   collaboration with majority of team members.
```

## Team Language Management

### Set Team Default
```
/undo:language ja --team-default

🌍 Setting Team Default Language

📋 Team Configuration:
   Previous Team Default: None
   New Team Default: Japanese (ja)
   Scope: All team members (unless individual override)

👥 Team Impact:
   Affected Members: 9 developers
   Will Switch Automatically: 6 developers (no personal preference)
   Will Keep Personal Preference: 3 developers (explicit settings)

📁 Configuration Files:
   Team Config: ~/.ccundo/team-config.json
   Individual Configs: ~/.ccundo/config.json (per user)

✅ Team default set to Japanese (ja)

📢 Team Notification:
   All team members will be notified of language change
   Developers can override with personal preference if needed
   Use /undo:language en to override personally

💡 Next Steps:
   1. Notify team members of new default
   2. Provide language override instructions
   3. Update team documentation in Japanese
```

### Language Override
```
/undo:language en

🌍 Personal Language Override

📋 Override Configuration:
   Team Default: Japanese (ja)
   Personal Preference: English (en)
   Result: You will see English interface

👥 Team Collaboration:
   ✅ You can still work with Japanese-speaking team members
   ✅ Checkpoint names and operations remain language-neutral
   ✅ Exported sessions work across language settings
   ⚠️  Interface messages will be in English for you only

🔄 Synchronization:
   Operation IDs: Language-neutral
   Timestamps: Language-neutral
   File paths: Language-neutral
   Checkpoint names: Language-neutral (recommended)

💡 Best Practices:
   • Use English names for shared checkpoints
   • Comment your operations in team language when sharing
   • Consider learning basic Japanese commands for team meetings
```

## Language-Specific Features

### Japanese Interface Example
```
/undo:language ja

# After switching to Japanese, all commands show in Japanese:

/undo:list
📊 Claude Codeセッション操作履歴

🔥 アクティブな操作 (3件):
1. [実行済み] ファイル編集 - 2分前
   ID: toolu_01XYZ...
   ファイル: /project/src/app.js
   コンテキスト: TDD緑フェーズ

2. [実行済み] ファイル作成 - 5分前
   ID: toolu_01ABC...
   ファイル: /project/src/utils.js
   コンテキスト: TDD赤フェーズ

🧪 TDD状態:
   現在のフェーズ: 緑 (全テスト成功)
   最新チェックポイント: red_phase_issue_123
   推奨アクション: リファクタリングまたは新機能実装

📋 CCPM状態:
   現在のイシュー: #123 - ユーザー認証
   進捗: 80%完了
   エピック: ユーザー管理 (60%完了)
```

### German Interface Example
```
/undo:language de

# Nach dem Wechsel zu Deutsch werden alle Befehle auf Deutsch angezeigt:

/undo:list
📊 Claude Code Sitzungsoperationen

🔥 Aktive Operationen (3):
1. [AKTIV] Datei_bearbeitung - vor 2 Minuten
   ID: toolu_01XYZ...
   Datei: /project/src/app.js
   Kontext: TDD Grün-Phase

2. [AKTIV] Datei_erstellen - vor 5 Minuten
   ID: toolu_01ABC...
   Datei: /project/src/utils.js
   Kontext: TDD Rot-Phase

🧪 TDD-Status:
   Aktuelle Phase: Grün (alle Tests bestanden)
   Letzter Checkpoint: red_phase_issue_123
   Empfohlene Aktion: Refactoring oder neue Funktion implementieren

📋 CCPM-Status:
   Aktuelles Issue: #123 - Benutzerauthentifizierung
   Fortschritt: 80% abgeschlossen
   Epic: Benutzerverwaltung (60% abgeschlossen)
```

### French Interface Example
```
/undo:language fr

# Après avoir basculé en français, toutes les commandes s'affichent en français:

/undo:list
📊 Opérations de session Claude Code

🔥 Opérations actives (3):
1. [ACTIF] modification_fichier - il y a 2 minutes
   ID: toolu_01XYZ...
   Fichier: /project/src/app.js
   Contexte: Phase TDD Verte

2. [ACTIF] création_fichier - il y a 5 minutes
   ID: toolu_01ABC...
   Fichier: /project/src/utils.js
   Contexte: Phase TDD Rouge

🧪 État TDD:
   Phase actuelle: Verte (tous les tests réussis)
   Dernier checkpoint: red_phase_issue_123
   Action recommandée: Refactoring ou implémentation de nouvelle fonctionnalité

📋 État CCPM:
   Issue actuel: #123 - Authentification utilisateur
   Progrès: 80% terminé
   Epic: Gestion des utilisateurs (60% terminé)
```

## Language Coordination Features

### Language Detection
```
/undo:language auto-detect

🌍 Auto-Detecting Language Preferences

🔍 Detection Sources:
   1. System Locale: ja_JP.UTF-8 → Japanese
   2. Git Config: user.language = en → English
   3. IDE Settings: VS Code language = ja → Japanese
   4. Team Project: .ccundo-team-lang = ja → Japanese

📊 Detection Results:
   Recommended Language: Japanese (ja)
   Confidence: 75% (strong match)
   Fallback: English (en)

🎯 Auto-Configuration:
   ✅ Set personal language to Japanese
   ✅ Respect team default setting
   ✅ Configure locale-appropriate time formats

💡 Manual Override Available:
   Use /undo:language [code] to override auto-detection
```

### Language Migration
```
/undo:language migrate-checkpoints --from=en --to=ja

🔄 Migrating Checkpoint Names

📋 Migration Analysis:
   Checkpoints Found: 8
   English Names: 5 (migration candidates)
   Already Localized: 3 (skip)

🌍 Migration Preview:
   red_phase_issue_123 → 赤フェーズ_issue_123
   green_implementation → 緑実装フェーズ
   pre_refactor_stable → リファクタ前安定版
   issue_baseline → イシューベースライン
   production_ready → プロダクション準備完了

⚠️  Team Impact:
   Shared checkpoints will be renamed for all team members
   Consider team consensus before migration

? Proceed with migration:
❯ Yes, migrate all checkpoint names
  No, keep current names
  Interactive selection (choose which to migrate)

✅ Migration completed: 5 checkpoints renamed
📢 Team notification: Checkpoint names updated to Japanese
💡 Use /undo:language migrate-checkpoints --from=ja --to=en to reverse
```

## Configuration Management

### Language Profiles
```
/undo:language profile create japanese-dev

📝 Creating Language Profile: japanese-dev

🌍 Profile Configuration:
   Name: japanese-dev
   Primary Language: Japanese (ja)
   Fallback Language: English (en)
   Time Format: Japanese (24-hour)
   Date Format: YYYY/MM/DD
   Number Format: Japanese locale

📋 TDD Integration:
   Phase Names: 赤フェーズ, 緑フェーズ, リファクタ
   Test Status: 成功, 失敗, スキップ
   Checkpoint Prefixes: チェックポイント_

📊 CCPM Integration:
   Issue States: 開始, 進行中, 完了
   Epic Tracking: エピック進捗
   Milestone Names: マイルストーン

✅ Profile created: japanese-dev
🔄 Use /undo:language profile activate japanese-dev to apply

📁 Profile Location: ~/.ccundo/profiles/japanese-dev.json
```

### Reset to Defaults
```
/undo:language --reset

🔄 Resetting Language Configuration

📋 Reset Actions:
   ✅ Personal language → English (en)
   ✅ Remove team default override
   ✅ Clear custom profiles
   ✅ Reset checkpoint naming conventions
   ✅ Restore default time/date formats

⚠️  Impact:
   All ccundo commands will display in English
   Checkpoint names remain as-is (not translated)
   Team members keep their individual preferences

✅ Language configuration reset to defaults
🌍 ccundo interface now in English
💡 Use /undo:language [code] to set new preferences
```

## Error Handling

### Unsupported Language
```
❌ Language not supported: pt

🌍 Supported Languages:
   • en (English)
   • ja (Japanese)
   • fr (French)
   • es (Spanish)
   • de (German)

💡 Language Request:
   Portuguese (pt) support can be requested via:
   • GitHub issue: github.com/RonitSachdev/ccundo/issues
   • Community contribution welcome
   • Template available for translators
```

### Configuration Conflicts
```
⚠️  Language configuration conflict

🔍 Issue:
   Personal Setting: English (en)
   Team Default: Japanese (ja)
   Project Requirement: German (de)

💡 Resolution Options:
   1. Keep personal preference (English)
   2. Follow team default (Japanese)
   3. Follow project requirement (German)
   4. Create custom profile for this project

? Select resolution:
❯ Keep personal preference
  Follow team default
  Follow project requirement
  Create project-specific profile
```

## Integration Benefits
- Seamless international team collaboration
- Consistent interface across different locales
- Preserves technical operation neutrality
- Supports mixed-language team environments
- Professional multilingual development workflow

## Related Commands
- `/undo:list` - Operations list (in selected language)
- `/undo:checkpoint` - Create checkpoints (language-aware naming)
- `/undo:sessions` - Session management (localized interface)
- All `/undo:*` commands support selected language interface