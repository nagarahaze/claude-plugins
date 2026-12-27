# config-keeper

Claude への指示(rules、skills、plugins、hooks、settings)を、決まりに沿って管理するプラグインです。

## 前提となるソフト
| ソフト | 何に使うか | 区分 | 有無の確認(全環境共通) | 入手先 |
| --- | --- | --- | --- | --- |
| Claude Code | このプラグインを動かす | 必須 | `claude --version` | https://code.claude.com/docs/en/setup |

ほかに追加のソフトは要りません。

| スキル | 使う場面 |
| --- | --- |
| `manage-config` | 決まりやスキル、プラグインを追加・変更・移動・片付けるとき |
| `audit-config` | 置き場所の間違い、重複、矛盾、不要なものを点検するとき(報告のみ) |

管理の決まりの正本は `skills/manage-config/` の中にあります。

プラグインは自動で守らせる力を持たないので、必ず使わせたいプロジェクトでは `CLAUDE.md` に「追加・変更の前に `manage-config` を使う」と書きます。
