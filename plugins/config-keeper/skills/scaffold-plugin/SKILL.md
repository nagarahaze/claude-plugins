---
name: scaffold-plugin
description: 新しいプラグインや、プラグインの中の新しいスキルのファイルを、ひな形から作る。「プラグインを作って」「この作業をプラグインにして」と頼まれたとき、または plugins/ にプラグインやスキルを足すときに使う。置き場所の判断と既存のものの変更・移動・削除は manage-config、点検は audit-config を使う。
---

# プラグインのひな形を作る

## 手順
1. 作業の内容と使う場面を確かめる。依頼から分かることは聞かない。似たスキルがないかも見る。共通のプラグインは `~/Claude/Projects/claude-plugins` に作る。今のフォルダが違えば、作る場所を確かめる。
2. `${CLAUDE_SKILL_DIR}/assets/plugin-template/` を読み、必要なファイルだけを `plugins/<plugin-name>/` に作る。`example-skill` は実際のスキル名に変え、使わない `scripts/` `references/` `assets/` は作らない。`plugin.json` の `<作者名>` は、そのプラグインの作者名に置き換える(分からなければ確かめる)。
3. 既存のプラグインにスキルを足すときは、そのプラグインの README の表と、必要なら説明文を直す。新しいプラグインのときは、リポジトリの README にプラグインの表があれば足し、`.claude-plugin/marketplace.json` があれば `plugins` に追記する: `{ "name": "<plugin-name>", "source": "./plugins/<plugin-name>", "description": "..." }`
4. `claude plugin validate ./plugins/<plugin-name>` を実行し、`marketplace.json` があれば `claude plugin validate .` も実行する。エラーは直す。実行できないときは、できなかったと伝える。
5. スクリプトを作ったら、小さいサンプルで一度実行して確かめる。実行できないときは、未確認として伝える。
6. 作ったファイル、確認したこと、未確認のことを伝える。インストール、ユーザー設定の変更、commit、push は頼まれるまでしない。

## 決まり
作る前に次の2つを読み、従う。

- 名前、SKILL.md と plugin.json の書き方、スクリプト、前提ソフト、Python がないとき、Web の参照: `${CLAUDE_PLUGIN_ROOT}/skills/manage-config/references/writing.md`
- フォルダの構成、資料の置き分け(`references/` と `assets/`)、公式の仕様を確認するとき: `${CLAUDE_PLUGIN_ROOT}/skills/manage-config/references/structure.md`

ひな形を使うときは、次も守る。

- スクリプトは `${CLAUDE_SKILL_DIR}/scripts/<file>` で指定する。
- 前提ソフトは、ひな形の `README.md` の表に書く。
- rules や `CLAUDE.md` はプラグインに入れない。守らせたい決まりは、使うプロジェクトの `CLAUDE.md` か `.claude/rules/` に置くよう案内する。
- パスワードやトークンを書かない。
- フック、MCP、サブエージェントなどの仕様は、`plugin-dev` プラグインのスキルがあれば使う。上の2つの決まりと食い違うときは、2つの決まりを優先する。
