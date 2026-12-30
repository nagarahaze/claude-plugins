# 作る、直す、共通化する、片付ける

## 共通の決まりの読み込み
共通の決まりを `claude-rules` で管理している場合、`~/.claude/CLAUDE.md` に次の行を書く(パスは置き場所に合わせる。ひな形は `claude-rules` の `assets/user/`)。管理していない場合は、決まりを直接書く。

```
@~/Claude/Projects/claude-rules/user/CLAUDE.md
```

`~/Claude/Local/` のファイルは `@` で読み込まず、必要なときに読む。無ければ作る(ひな形は `claude-rules` の `assets/local/`)。

## claude.ai で使う
claude.ai の指示欄には `claude-rules` の `user/instructions.md` を貼る。プラグインは claude.ai の「Customize」→「Plugins」で `claude-plugins` をマーケットプレイスとして追加する。手順は各リポジトリの README。

## rules の分類を使う
`claude-rules` の `rules/<分類>/` を、次の形で使う。コマンドは `claude-rules` の README「rules を分類ごとに使う」。

- 自分のすべてのプロジェクトで使う: `~/.claude/rules/<持ち主>/<リポジトリ名>/<分類>` を、分類のフォルダへのリンク(Windows はジャンクション)にする。
- 特定のプロジェクトやクラウドのセッションで使う: そのプロジェクトの `.claude/rules/<持ち主>/<リポジトリ名>/<分類>/` へフォルダごと写す。リンクにはしない(`paths` 付きの決まりが読み込まれない)。
- ユーザー側にリンクした分類は、手元の PC で使うプロジェクトへは写さない。クラウドで使う分類は写す。

## クラウドで使う
クラウドのセッションには PC の `~/.claude` が持ち込まれず、PC の設定で有効にしたプラグインも使えない。

- 共通のスキル: claude.ai で有効にする。
- 共通の rules の分類: そのプロジェクトの `.claude/rules/<持ち主>/<リポジトリ名>/<分類>/` へ写す。
- そのプロジェクトで必ず守る決まり: `CLAUDE.md` か `.claude/rules/` に書く。
- そのプロジェクトだけのスキルとサブエージェント: `.claude/skills/` `.claude/agents/` に置く。

## 作る
1. 適用範囲(`SKILL.md` の「書き残すかと適用範囲」)が汎用なら共通の置き場所(下の「共通化する」の行き先)に、固有ならそのプロジェクト(`CLAUDE.md`、または `.claude/` の `rules/` `skills/` `agents/` `output-styles/` `workflows/`)に作る。
2. その決まりやスキルが使われる依頼を1回試し、指示どおりに動くことを確かめる。試せないときは未確認と伝える。

## 直す
1. 正本を直す。写しがあれば、写しも同じ内容にする。写しは次のとおり。
   - `scaffold-plugin` のひな形の `example-skill` にある Python の確認: 正本は [writing.md](writing.md)。
   - プロジェクトへ写した rules の分類: 正本は `claude-rules` の `rules/<分類>/`。
   - `claude-rules` の README にある標準の構成の表: 正本は [structure.md](structure.md)。
   - [writing.md](writing.md) の「Python がないとき」: 正本は `claude-rules` の `user/CLAUDE.md`。
   - `claude-rules` の README の「アップロードの決まり」: 正本は [git-and-secrets.md](git-and-secrets.md)。
   - `claude-rules` の README の退避の決まり: 正本はこの資料の「片付ける」。
   - [structure.md](structure.md) の `claude-rules` の構成の表: 正本は `claude-rules` の README。
2. 食い違う記述がほかにないか探す。

## 共通化する
1. プロジェクトに置いたものが別のプロジェクトでも必要になったら、汎用として共通へ移す。
2. 常に守る短い決まりは `claude-rules` の `user/instructions.md` へ、Claude Code だけの決まりは `user/CLAUDE.md` へ、テーマ別の決まり(rules)は `rules/<分類>/` へ、手順と分野の知識は `claude-plugins` の `plugins/` のプラグインへ移す。プロジェクト固有のものは、そのプロジェクトのリポジトリに残す。
3. 元は片付ける(下の手順)。二重に残さない。

## 片付ける
1. すぐには削除せず、リポジトリ直下の `_retired/<YYYY-MM-DD>/` に元のフォルダ構成で移す。`CLAUDE.md`、`SKILL.md`、rules、サブエージェントなどの指示ファイルは、読み込まれないように末尾に `.old` を付ける。
2. プラグインは `.claude-plugin/marketplace.json` の一覧と、`claude-plugins` の README の表からも外す。
3. 正本のほかに残るものも外す。rules の分類は `~/.claude/rules/` のリンクと各プロジェクトの写し(コマンドは `claude-rules` の README)、プラグインは claude.ai の追加と `claude plugin uninstall <plugin-name>@nagarahaze-plugins`。`~/.claude` の変更や削除になるものは、対象を示して確認を取ってから行う。
4. 戻し方(移した先と元の場所)を伝える。

## プラグインの追加と使い始め
1. `plugins/<plugin-name>/` に作り、`marketplace.json` の `plugins` に追記する。
2. `claude plugin validate ./plugins/<plugin-name>` と `claude plugin validate .` を実行する。
3. 使い始めるとき(ユーザー設定が変わる): 一覧を追加し(GitHub のリポジトリは `claude plugin marketplace add nagarahaze/claude-plugins`、手元で開発中は `claude plugin marketplace add ./`)、 `claude plugin install <plugin-name>@nagarahaze-plugins`
4. 全体で有効にするのは汎用のものだけ。分野別は、使うプロジェクトのフォルダで `claude plugin install <plugin-name>@nagarahaze-plugins --scope project` を実行する(何も付けないと全体で有効になる)。
