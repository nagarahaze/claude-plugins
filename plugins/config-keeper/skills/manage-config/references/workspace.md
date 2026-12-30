# プロジェクト、リポジトリ、セッション、作業フォルダ、ルール、プラグインの在り方

Claude Code の動きは 2026-12-31 に公式ドキュメント([cloud-environments](https://code.claude.com/docs/en/cloud-environments)、[claude-projects](https://code.claude.com/docs/en/claude-projects)、[memory](https://code.claude.com/docs/en/memory)、[settings](https://code.claude.com/docs/en/settings)、[discover-plugins](https://code.claude.com/docs/en/discover-plugins)、[worktrees](https://code.claude.com/docs/en/worktrees))で確認した内容。食い違いを疑うときだけ読み直す。

## 全体
- 共通で配るものは2つ。決まりは `claude-rules` の rules、手順と知識は `claude-plugins` のプラグイン。
- `claude-rules` の適用先はプロジェクトのリポジトリだけ。プラグインの適用先はユーザーかプロジェクト。
- `~/.claude/CLAUDE.md` と claude.ai の指示欄には、プロジェクトが無いチャットやセッションにも要る最小限の共通の決まりだけを同じ内容で置く。指示欄は利用者が貼る。詳しい決まりは `claude-rules` の分類をプロジェクトへ写す。
- `~/.claude/rules/` と、プロジェクトをまたぐ個人用のフォルダに、決まりや情報を置かない。
- 仕組みは、Claude と Claude Code ができる操作で組む。設定画面への貼り直しのように、手で繰り返す操作を前提にしない。指示欄の貼り直しは、最小限の決まりを変えたときだけ利用者に頼む。
- 規約や法律に反する疑いのあることはしない。

## プロジェクト
- claude.ai のプロジェクトは目的ごとに1つ作り、必要なリポジトリを追加する。
- 1つのプロジェクトは、複数のリポジトリを持てる。リポジトリごとに `CLAUDE.md` と `.claude/` を持つ。
- claude.ai のプロジェクトは1人用。指示(project instructions)と共有メモリは、そのプロジェクトのスレッドだけに効く。複数のリポジトリや別のプロジェクトで守る決まりは、リポジトリに置く。

## リポジトリ
- 成果物ごとに1つ作る。名前は半角英小文字とハイフン。
- 正本は GitHub。公開範囲、入れないもの、push 前の確認は [git-and-secrets.md](git-and-secrets.md)。
- commit は Claude が作業の区切りで行う。push と PR の作成は依頼か確認の後に行う。
- Claude Code (Cloud) の作業と、共通の決まりのリポジトリの変更は PR にする。手元の小さな修正は main に commit する。
- Claude Code (Cloud) に届けるものは push する。
- `CLAUDE.local.md` と `.claude/settings.local.json` は commit しない。

## セッション
- 1つの作業につき1つのセッションを使う。
- 指示ファイルとプラグインを直したら、新しいセッションで確かめる。
- Claude Code (Local) で同じリポジトリを並行して直すときは、worktree を分ける(`claude --worktree <名前>`、デスクトップアプリは並行セッション)。新しい worktree は、既定ではリポジトリの既定ブランチから作られる。
- claude.ai のプロジェクトのスレッドは、それぞれ別のセッションで、会話の文脈を持ち越さない。引き継ぐ内容は、リポジトリのファイル、Issue、PR に残す。

## 作業フォルダ
- リポジトリは `~/Claude/Projects/` の下に並べて置く。
- Claude Code (Local) は、作業フォルダとその親の `CLAUDE.md` を開始時に読む。下の階層の `CLAUDE.md` と `.claude/rules/` は、その階層のファイルを読み書きしたときに読む。
- 共有の `.claude/settings.json` は、開いた作業フォルダのものだけが読まれる。hooks や権限を効かせるリポジトリは、そのフォルダを開く。
- `--add-dir` で足したフォルダの指示ファイルは、既定では読まれない。

## ルール
- 置き場所と書き方は `SKILL.md` の表と [writing.md](writing.md)、写し方は [procedures.md](procedures.md) の「共通の決まりを写す」。
- 分類は内容ごとに分け、必要になったら足す。使う分類だけを写す。写したファイルは直接編集しない。
- 写しを更新するときは、`claude-rules` の最新を取り込み、そのリポジトリのブランチか PR で分類のフォルダを写し直す。
- 決まりを直すときは、`claude-rules` を含むセッションで `claude-rules` の側を直し、その後で写し直す。
- あるリポジトリだけの決まりは、複数のリポジトリを同じセッションで扱っても取り違えないように、対象のリポジトリを文に書くか、`paths` で限る。

## プラグイン
- 使うプラグインは1つずつ選んで入れる。自分のすべてのプロジェクトで使うものはユーザー単位、特定のリポジトリで使うものは `--scope project`(`.claude/settings.json` に記録され、commit する)。
- `--scope project` の記録があっても、使う人は clone ごとに `claude plugin install <name>@<marketplace> --scope project` を1回実行する。
- Claude Code (Cloud) で使うプラグインは、claude.ai のアカウント(Customize の Plugins)に追加し、新しいセッションを始める。

## Claude Code (Cloud) に届くもの
| 届く | 届かない |
| --- | --- |
| リポジトリの `CLAUDE.md`、`.claude/rules/`、`.claude/skills/`、`.claude/agents/` | `~/.claude/` の指示、スキル、設定 |
| claude.ai で有効にしたスキルとプラグイン | `.claude/settings.local.json`、Git に入れていないファイル |
| リポジトリが1つのセッションでは、`.claude/settings.json` の hooks と deny、ask | リポジトリの `settings.json` で宣言したマーケットプレイス |

リポジトリが複数のセッションでは、各リポジトリの `settings.json` のうち `enabledPlugins` と `extraKnownMarketplaces` だけが読まれ、hooks、権限、`env` は読まれない。必ず守ることは `CLAUDE.md` と rules に書く。
