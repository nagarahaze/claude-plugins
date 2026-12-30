# フォルダ構成と名前

このリポジトリでの構成の決まりは、このファイルが正本です。標準の構成は公式の仕様が元で、2026-12-27 に確認した内容を載せています。

| 区分 | 意味 |
| --- | --- |
| 標準 | 公式の仕様にある名前と場所 |
| 慣例 | 公式の例に出てくる、または Git などで広く使う名前。置くだけでは Claude は読み込まない |
| 独自 | 自分で決めた名前や使い方(標準の名前を別の場所で使う場合も含む) |

載っていても、**空のフォルダは作らない。** 入れるものができたときに作る。

目次: 決め方 / プラグインのリポジトリ / プラグインの中 / スキルの中 / プロジェクト / ユーザー(`~/.claude/`) / 自分だけのフォルダ(`~/Claude/Local/`) / 共通の決まりのリポジトリ(`claude-rules`、使う場合) / 独自の名前を足す条件 / 公式の仕様を確認するとき

## 決め方
1. Claude と Agent Skills の標準の名前を使う。
2. 標準にない場所が必要なときも、同じ意味の標準の名前を使う(資料は `references/`、ひな形と素材は `assets/`、実行するコードは `scripts/`)。
3. `rules/` という名前は `.claude/rules/`、`~/.claude/rules/`、`claude-rules` の `rules/` にだけ使う。
4. Claude に読ませない作業用と退避は、先頭に `_` を付ける。

## プラグインのリポジトリ
| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `.claude-plugin/marketplace.json` | 標準 | プラグインの一覧 |
| `plugins/` | 慣例 | プラグインを並べるフォルダ |
| └ `<name>/` | 慣例 | プラグイン本体 |
| `references/` | 独自 | リポジトリの資料 |
| `README.md` | 慣例 | 説明 |
| `.gitignore` `.gitattributes` | 慣例 | Git の設定 |
| `CLAUDE.md` | 標準 | このリポジトリで作業するときの決まり |
| `_work/` | 独自 | 作業用(Git に入れない) |
| `_retired/` | 独自 | 退避(Git に入れない) |

## プラグインの中
| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `.claude-plugin/plugin.json` | 標準 | プラグインの情報。`.claude-plugin/` にはこれだけを置く |
| `skills/` | 標準 | スキルを置くフォルダ |
| └ `<name>/` | 標準 | 1つ分のフォルダ |
| 　└ `SKILL.md` | 標準 | スキル |
| `agents/` | 標準 | サブエージェント |
| `hooks/hooks.json` | 標準 | フック |
| `.mcp.json` | 標準 | MCP サーバー |
| `.lsp.json` | 標準 | 言語サーバー |
| `output-styles/` | 標準 | 出力スタイル |
| `workflows/` | 標準 | ワークフロー(`.js`) |
| `themes/` | 標準 | 配色テーマ |
| `monitors/monitors.json` | 標準 | モニター |
| `bin/` | 標準 | 有効な間、PATH に入る実行ファイル。claude.ai と Cowork はこのフォルダを持つプラグインを入れない |
| `evals/` | 標準 | 評価の問題 |
| `scripts/` | 慣例 | フックなどが呼ぶコード(Python) |
| `README.md` | 慣例 | 使い方と、前提となるソフト |

プラグイン直下の `CLAUDE.md` は読み込まれないので置かない。

## スキルの中
| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `SKILL.md` | 標準 | 必須。手順の本体 |
| `scripts/` | 標準 | 実行するコード(Python) |
| `references/` | 標準 | 必要なときに読む資料 |
| `assets/` | 標準 | 出力に使うひな形、画像、データ |
| `evals/` | 標準 | 評価の問題を置くフォルダ |
| └ `evals.json` | 標準 | skill-creator で使う評価の問題 |
| └ `files/` | 標準 | 評価で入力に使うファイル |

置き分け: Claude が読んで判断に使うものは `references/`、出力にそのまま使う・コピーするものは `assets/`。見本も同じ基準でどちらかに置く。

## プロジェクト
| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `CLAUDE.md` | 標準 | 毎回読むこと |
| `CLAUDE.local.md` | 標準 | 自分だけの指示(Git に入れない) |
| `.mcp.json` | 標準 | チームで共有する MCP サーバー |
| `.worktreeinclude` | 標準 | 新しい worktree に写すファイルの指定 |
| `.claude/` | 標準 | Claude Code の設定などを置くフォルダ |
| └ `settings.json` | 標準 | 権限、hooks、環境変数、プラグインの有効化 |
| └ `settings.local.json` | 標準 | 自分だけの設定(Git に入れない) |
| └ `rules/` | 標準 | テーマ別の決まり |
| └ `skills/` | 標準 | プロジェクトのスキル |
| └ `agents/` | 標準 | サブエージェント |
| └ `output-styles/` | 標準 | 出力スタイル |
| └ `workflows/` | 標準 | ワークフロー |
| └ `agent-memory/` | 標準 | サブエージェントの記憶 |
| `references/` | 独自 | 資料 |
| `assets/` | 独自 | ひな形と素材 |
| `scripts/` | 独自 | 実行するコード |

ソースコードのフォルダは、使う言語や道具の慣例に従う。

## ユーザー(`~/.claude/`)
リポジトリにしない。

すべてのプロジェクトで使うスキル、サブエージェント、ワークフロー、出力スタイル、配色テーマはプラグインで管理し、ここには置きません。

| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `CLAUDE.md` | 標準 | すべてのプロジェクトで読む指示 |
| `settings.json` | 標準 | 自分の既定の設定 |
| `rules/` | 標準 | すべてのプロジェクトで使う決まり |
| `agent-memory/` | 標準 | サブエージェントの記憶 |
| `keybindings.json` | 標準 | キー割り当て |
| `projects/` | 標準 | プロジェクトごとの記録を置くフォルダ |
| └ `<project>/` | 標準 | 1つのプロジェクトの分 |
| 　└ `memory/` | 標準 | 自動メモリ(Claude が書く) |
| `plugins/` | 標準 | 入れたプラグイン(Claude が管理する) |
| `~/.claude.json`(`~/.claude/` の外) | 標準 | アプリの状態、個人の MCP サーバー(Claude が管理する) |

このほかに、会話の記録やキャッシュなど、アプリが作るファイルがある。

## 自分だけのフォルダ(`~/Claude/Local/`)
区分は独自。セキュリティに関わる情報(ユーザーID、パスワード、サーバーの接続先など)で Git で管理できないものと、その PC だけの事情を置き、どのリポジトリにも入れない。無い環境では作る。

| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `secrets.md` | 独自 | ユーザーID、パスワード、接続先などの一覧。必要なときだけ読む |
| `<分類>.md` | 独自 | PC の事情などの分類ごとの情報。必要なときだけ読む |

## 共通の決まりのリポジトリ(`claude-rules`、使う場合)
構成の正本はそのリポジトリの `README.md`。ここは置き場所を決めるための要約。

| 場所 | 区分 | 入れるもの |
| --- | --- | --- |
| `CLAUDE.md` | 標準 | このリポジトリで作業するときの決まり |
| `user/instructions.md` | 独自 | 常に守る短い共通の決まり(claude.ai の指示欄にも貼る) |
| `user/CLAUDE.md` | 独自 | `instructions.md` を取り込み、Claude Code だけの決まりを足す(`~/.claude/CLAUDE.md` から読み込む) |
| `rules/` | 独自 | テーマ別の決まり(あるときだけ作る)。分類ごとのフォルダ(`rules/<分類>/`)に分け、使う分類と置き先を選ぶ。自分のすべてのプロジェクトで使う分類は `~/.claude/rules/<持ち主>/<リポジトリ名>/<分類>`(例: `nagarahaze/claude-rules/<分類>`)をリンク(Windows はジャンクション)にする。特定のプロジェクトやクラウドで使う分類は `.claude/rules/<持ち主>/<リポジトリ名>/<分類>/` へ写す |
| `assets/` | 独自 | ひな形を置くフォルダ |
| └ `project/` | 独自 | 新しいプロジェクトへ写すひな形 |
| └ `user/` | 独自 | `~/.claude/CLAUDE.md` へ写すひな形 |
| └ `local/` | 独自 | `~/Claude/Local/` へ写すひな形 |
| `references/` | 独自 | 決めた理由などの資料 |

## 独自の名前を足す条件
次をすべて満たすときに足し、該当する表に1行を追加する。
- 表の場所では、意味が合わない。
- 入れるものが今ある(予定だけでは作らない)。
- 名前の付け方が、ほかの場所とそろう(半角英小文字とハイフン、中身が分かる名詞、まとまりは複数形)。

## 公式の仕様を確認するとき
まずこの資料と `writing.md` で判断する。下の「読むとき」に当たる場合だけ、そのページを1つ読む。取得はページ単位なので、見出しを指定しても取得量が減るとは限らない。目的の見出しを読んで答えが分かったら止め、ページ内のリンク先は開かない。長いページは途中で切れることがある。見出しが見つからなければ「未確認」と伝え、別のページを探し回らない。見出しは 2026-12-28 に確認した。

| ページ | 読むとき | 見る見出し | これが分かれば止める | 読まない場合 |
| --- | --- | --- | --- | --- |
| https://code.claude.com/docs/en/plugins/manifest-reference (長い) | `claude plugin validate` の `plugin.json` や部品の場所の指摘を「プラグインの中」の表で直せないとき。表にない `plugin.json` の項目を使うとき | `Fields`、`Standard layout`、`Path rules` | 対象の項目名、型、置き場所 | 検査が通り、表にある部品と項目だけを使う |
| https://code.claude.com/docs/en/plugin-marketplaces (中) | `marketplace.json` の検査、追加、インストールが失敗したとき。`source` を今と違う形にするとき | `Rules for plugin entries`、`Choose a plugin source`、`Problems that validation reports`、`Problems that surface when you add or install` | 失敗の原因か、`source` の書き方 | 一覧に `./plugins/<name>` の行を足すだけ |
| https://code.claude.com/docs/en/claude-directory (長い) | プロジェクトや `~/.claude` の、下の表にないファイル名を扱うとき。置いたファイルが読み込まれないとき | `File reference` | そのファイルの場所と読み込まれる条件 | 表にある場所に置き、読み込まれている |
| https://agentskills.io/specification (短い) | スキルの標準の frontmatter 項目や、`name` `description` の制限が `writing.md` と違うと疑うとき | `Frontmatter`、`Optional directories` | その項目の制限 | `name` と `description` だけを `writing.md` の範囲で書く |
| https://code.claude.com/docs/en/skills (とても長い) | Claude Code 独自の frontmatter 項目を使うとき。スキルが呼ばれない、呼ばれすぎるとき | `Frontmatter reference`、`Skill not triggering`、`Skill triggers too often`、`Skill descriptions are cut short` | 項目の書き方か、呼ばれない原因 | 上の短い仕様で足りる |
