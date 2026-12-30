# config-keeper

Claude への指示(rules、skills、plugins、hooks、settings)を、決まりに沿って管理し、プラグインをひな形から作るプラグインです。

## 前提となるソフト
| ソフト | 何に使うか | 区分 | 有無の確認(全環境共通) | 入手先 |
| --- | --- | --- | --- | --- |
| Claude Code | このプラグインを動かす | 必須 | `claude --version` | https://code.claude.com/docs/en/setup |

追加のソフトは要りません。作ったプラグインにスクリプトやフックを入れる場合は、そのプラグインの README に前提ソフトを書きます。スクリプトは Python(<https://www.python.org/downloads/>)にそろえます。ひな形の `example-skill` がその例です。Python がないときは入手先を案内し、Python を使う作業を止めます。入れた後はアプリや端末を開き直します。

## 使い方
| スキル | 使う場面 |
| --- | --- |
| `manage-config` | 管理: 置き場所を決めて、決まりやスキル、プラグインを追加・変更・移動・片付けるとき。プロジェクトの `CLAUDE.md` のひな形と、プロジェクト、リポジトリ、セッション、作業フォルダの使い方を持つ |
| `scaffold-plugin` | 作成: 新しいプラグインやスキルのファイルを、ひな形から作るとき |
| `write-docs` | 文章: 資料、説明の文書、図、決まりの文章を作る・直すとき |
| `audit-config` | 点検: 置き場所の間違い、重複、矛盾、不要なものを調べるとき(報告のみ) |

プラグインを作るときは、`plugins/` を置きたいフォルダで Claude Code を開き、「〇〇するプラグインを作って」と頼むか、`/config-keeper:scaffold-plugin` を実行します。一般的な作り方(フック、MCP、サブエージェントなど)は、入っていれば `plugin-dev@claude-plugins-official` を使います。なくても動きます。

管理の決まりの正本は `skills/manage-config/` の中にあります。

プラグインは自動で守らせる力を持たないので、必ず使わせたいプロジェクトでは `CLAUDE.md` に「追加・変更の前に `manage-config` を使う」と書きます。
