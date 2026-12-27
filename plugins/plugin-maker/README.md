# plugin-maker

自分の決まりに沿ったプラグインを、ひな形から作るプラグインです。

## 使い方
`plugins/` を置きたいフォルダで Claude Code を開き、「〇〇するプラグインを作って」と頼むか、`/plugin-maker:create-plugin` を実行します。

## 前提となるソフト
| ソフト | 何に使うか | 区分 | 有無の確認(全環境共通) | 入手先 |
| --- | --- | --- | --- | --- |
| Claude Code | このプラグインを動かす | 必須 | `claude --version` | https://code.claude.com/docs/en/setup |

このプラグイン自体には、ほかに追加のソフトは要りません。作ったプラグインにスクリプトやフックを入れる場合は、そのプラグインの README に前提ソフトを書きます。スクリプトは Python(<https://www.python.org/downloads/>)にそろえます。ひな形の `example-skill` がその例です。Python がないときは入手先を案内して止まります(入れた後はアプリや端末を開き直します)。

## 公式の plugin-dev との分担
一般的な作り方(フック、MCP、サブエージェントなど)は、入っていれば `plugin-dev@claude-plugins-official` を使います。なくても動きます。
