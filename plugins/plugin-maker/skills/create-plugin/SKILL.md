---
name: create-plugin
description: 自分の決まりに沿った Claude Code のプラグインを、ひな形から新しく作る。「プラグインを作って」「この作業をプラグインにして」と頼まれたとき、または plugins/ にプラグインやスキルを追加するときに使う。
---

# プラグインを作る

## 手順
1. 作業の内容と使う場面を確かめる。依頼から分かることは聞かない。
2. `${CLAUDE_SKILL_DIR}/assets/plugin-template/` を読み、必要なファイルだけを `plugins/<plugin-name>/` に作る。`example-skill` は実際のスキル名に変え、使わない `scripts/` `references/` `assets/` は作らない。`plugin.json` の `<作者名>` は、そのプラグインの作者名に置き換える(分からなければ確かめる)。
3. `.claude-plugin/marketplace.json` があれば、`plugins` に追記する: `{ "name": "<plugin-name>", "source": "./plugins/<plugin-name>", "description": "..." }`
4. `claude plugin validate ./plugins/<plugin-name>` を実行し、`marketplace.json` があれば `claude plugin validate .` も実行する。エラーは直す。実行できないときは、できなかったと伝える。
5. スクリプトを作ったら、小さいサンプルで一度実行して確かめる。実行できないときは、未確認として伝える。
6. 作ったファイル、確認したこと、未確認のことを伝える。インストール、ユーザー設定の変更、commit、push は頼まれるまでしない。

## 決まり
### 構成と名前
- 1プラグイン = 1つの作業分野。1スキル = 1つの作業。
- 名前は半角英小文字、数字、ハイフン(64文字以内、連続ハイフンと先頭・末尾のハイフンは不可)。`claude` `anthropic` は入れない。
- スキル名は「動詞-対象」(例: `review-code`)。フォルダ名と `name` を一致させる。`helper` `utils` `tools` は使わない。
- フォルダの構成は、ひな形に合わせる。空のフォルダは作らず、使わないものは消す。`config-keeper` があれば、`manage-config` の references/structure.md に従う。
- スキルの資料の置き分け: Claude が読んで判断に使うものは `references/`、出力にそのまま使う・コピーするものは `assets/`。見本も同じ基準でどちらかに置く。
- rules や `CLAUDE.md` はプラグインに入れない。守らせたい決まりは、使うプロジェクトの `CLAUDE.md`(特定のファイルだけなら `paths` 付きの `.claude/rules/`)に置くよう案内する。

### SKILL.md と plugin.json
- frontmatter に `name` と `description` を書く。`description` は「何をするか」「いつ使うか」を三人称で、大事な用途を先に。
- 本文は500行未満。長い分は `references/` へ。
- パスは `/` で書く。スクリプトは「実行する」か「読む」かを明記する。
- 削除や外部送信をするスキルには `disable-model-invocation: true` を付ける。
- パスワードやトークンを書かない。
- `plugin.json` には `name` `description` `author` を書く。`version` は書かない。

### スクリプトと道具
- スクリプトは Python にそろえる。標準ライブラリを基本にし、追加のライブラリが要る場合は前提ソフトに書く。スクリプトは `${CLAUDE_SKILL_DIR}/scripts/<file>` で指定する。
- 手作業の手順は各環境の標準シェル(Windows は PowerShell、macOS は zsh、Linux は bash)を土台にし、追加の道具は必要な場合だけ使う。
- **前提ソフトを明記する。** ひな形の `README.md` の表に、名前、何に使うか、必須か特定の機能だけか、環境、有無の確認コマンド、公式の入手先を書く。無いときは入手先を案内し、勝手にインストールしない。
- 使っていない道具は書かない。試していない環境は「未確認」と書く。
- Python などを使うスキルは、手順の最初に有無を確認する。Python の場合: 確認は Windows が `py --version` か `python --version`、macOS と Linux が `python3 --version` か `python --version`。どれもバージョンが表示されなければ「ない」と扱う。ないときは公式の入手先(<https://www.python.org/downloads/>)を案内して Python を使う作業を止め、勝手にインストールせず、別の言語で書き直さない。利用者が入れた後はアプリや端末を開き直してもらって再確認する。Python を使わない作業は続けてよい。この内容はスキルの手順に書く。フックで Python を使うプラグインも、確認はスキルの手順で行う。
- `hooks/` は、そのプラグインの作業に必要なときだけ作る。
- 他のプラグインがなくても動くようにする。
- スキルに Web を参照させるときは、条件、URL と節、止める目安を書き、`references/` に要点があれば先に使う。

## 一般的な作り方
フック、MCP、サブエージェントなどの仕様は、`plugin-dev` プラグインのスキルがあれば使う。公式ドキュメント https://code.claude.com/docs/en/plugins/manifest-reference (長いページ)を読むのは、`claude plugin validate` の指摘をひな形とこの決まりで直せないときか、ひな形にない部品を入れるときだけ。見出し `Fields`、`Standard layout`、`Path rules` で項目名と置き場所が分かったら止め、リンク先は開かない。検査が通り、ひな形の部品だけなら読まない。上の決まりと食い違うときは、上の決まりを優先する。
