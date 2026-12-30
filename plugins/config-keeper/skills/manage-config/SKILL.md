---
name: manage-config
description: rules、CLAUDE.md、スキル、プラグイン、hooks、settings.json を追加・変更・移動・削除する前に使う。「この決まりを覚えて」「今後はこうして」「ルールにして」「スキルにして」「共通にして」「これはどこに書く?」と頼まれたときに、置き場所と手順を決める。プロジェクト、リポジトリ、セッション、作業フォルダ、ルール、プラグインの使い方や適用範囲を決めるとき、聞かれたときにも使う。
---

# Claude への指示を管理する

## 手順
使い方や適用範囲を聞かれた、または決めるときは [references/workspace.md](references/workspace.md) を読んで答える。指示ファイルを足す・直すときは、次の手順に進む。

1. 下の「書き残すかと適用範囲」で、書き残すかと、汎用か固有かを決める。
2. 同じ内容や食い違う内容がないか、ルールとスキル全体を探す。同じ内容があれば新しく作らず、それを直す。食い違いは合わせる。
3. 下の「どこに書くか」の表で種類と場所を決める。
4. [references/procedures.md](references/procedures.md) の手順で、追加・変更・共通化・片付けをする。名前や書き方は [references/writing.md](references/writing.md)、Git や公開に関わるときは [references/git-and-secrets.md](references/git-and-secrets.md) を読む。
5. 何をどこに書いたか、適用範囲と期間の判断、未確認のことを伝える。

インストール、ユーザー設定(`~/.claude`)の変更、commit、push、削除は、頼まれるまでしない。

## 書き残すかと適用範囲
| 期間 \ 適用範囲 | 汎用 | 固有 |
| --- | --- | --- |
| 永続 | 共通の置き場所に書く | そのプロジェクトに書く |
| 一時 | 書かない | 書かない |

| 判断 | 当てはまる条件 |
| --- | --- |
| 汎用 | 特定のプロジェクトのファイル、仕様、データを前提にせず、別のプロジェクトでも同じように守る |
| 固有 | 特定のプロジェクトのファイル、仕様、データを前提にする |
| 永続 | 利用者が「今後」「毎回」「常に」「ルールにして」などと指示した。または、別の作業でも同じ指示を受けた(同じ作業の中での言い直しは数えない) |
| 一時 | 今作っている物だけへの指定(例: この図のこの色、今回だけの出力形式) |

一時か永続かを判断できないときは、利用者に確かめる。汎用か固有かを判断できないときは、固有にする。

## リポジトリの分け方
正本は GitHub のリポジトリ。共通で使う2つは、どちらも `~/Claude/Projects/` の下の同じ名前のフォルダに置く。

| リポジトリ | 場所 | 中身 |
| --- | --- | --- |
| `claude-plugins`(共通) | `plugins/` | プラグイン本体 |
| `claude-plugins`(共通) | `.claude-plugin/marketplace.json` | プラグインの一覧 |
| `claude-rules`(共通) | `rules/common/` | すべてのプロジェクトへ写す決まり |
| `claude-rules`(共通) | `rules/<分類>/` | テーマ別の共通の決まり |
| `claude-rules`(共通) | `references/` | 決めた理由などの資料 |
| 各プロジェクト | `.claude/` | そのプロジェクト固有の決まり、スキル、設定 |
| 各プロジェクト | `references/` | そのプロジェクトの資料 |

- フォルダの構成と名前は [references/structure.md](references/structure.md)。リポジトリに入れないものと `~/.claude` の扱いは [references/git-and-secrets.md](references/git-and-secrets.md)。
- 共通の決まりのリポジトリ(`claude-rules`)がない環境では、決まりはそのプロジェクトの `CLAUDE.md` か `.claude/rules/` に書き、資料の置き場は利用者に確かめる。
- GitHub のリポジトリの作成は、頼まれるまでしない。

## どこに書くか
| 種類 | 共通の置き場所 | プロジェクトの置き場所 | 書くこと | 作る時 |
| --- | --- | --- | --- | --- |
| どのプロジェクトでも守る決まり | `claude-rules` の `rules/common/`(各プロジェクトへ写す) | `.claude/rules/<持ち主>/<リポジトリ名>/common/`(写し) | すべての作業で守る短い決まり | 毎回同じことを伝えたとき |
| 常の固有の決まり | なし(ひな形は [assets/project/CLAUDE.md](assets/project/CLAUDE.md)) | `<プロジェクト>/CLAUDE.md` | 毎回読むこと。前提、目的、実行と検査のコマンド、このプロジェクトだけの決まり | 毎回同じことを伝えたとき |
| rules | `claude-rules` の `rules/<分類>/`(写す元) | `.claude/rules/<テーマ>.md`、共通の分類を使う場合は `.claude/rules/<持ち主>/<リポジトリ名>/<分類>/`(写し) | テーマごとに分ける決まり。`paths` の有無は [references/writing.md](references/writing.md) で決める | テーマを分けて管理したいとき、ファイルの種類で限りたいとき |
| skills | プラグインにする(claude.ai に追加すると、Claude Code (Local) と (Cloud) へ同期される) | `.claude/skills/<name>/` | 繰り返す手順、分野の知識 | 同じ手順を2回頼んだとき |
| plugins | `claude-plugins` の `plugins/` | 有効化は `.claude/settings.json` | 共通で使うスキルや hooks | 汎用のスキルや hooks を置くとき |
| サブエージェント、出力スタイル、ワークフロー、配色テーマ | プラグインにする | `.claude/agents/` `.claude/output-styles/` `.claude/workflows/`(配色テーマはプラグインだけで持つ) | 役割を任せる、回答の形式を変える、多数のサブエージェントを回す、配色。書き方は [references/writing.md](references/writing.md) | スキルでは足りないとき |
| hooks、権限(settings) | プラグインの作業に必要な hooks だけ、そのプラグインに入れる。ほかの共通の hooks と権限は作らず、相談する | `.claude/settings.json` | 必ず止める、必ず実行すること | rules では守りきれないとき |
| 決めた理由 | `claude-rules` の `references/` | `references/` | 決めた理由。rules には結論だけ(経緯は Git の履歴か作業用のメモ) | 方針を決めたとき |

## 守ること
- 今の作業だけの指示は、ルール、スキル、自動メモリに書かない。
- `~/.claude/CLAUDE.md` と `~/.claude/rules/` には決まりを置かない。
- PC だけの情報は、そのプロジェクトの `CLAUDE.local.md`(Git に入れない)に書く。秘密の値は書かない([references/git-and-secrets.md](references/git-and-secrets.md))。
- 正本は1か所。共通の決まりをプロジェクトの `CLAUDE.md` に書き写さない。違う扱いは「このプロジェクトでは〜」と書く。
- 共通の決まりは rules のフォルダごとプロジェクトへ写す。直すのは正本で、直したら写し直す。
- Claude Code (Cloud) のセッションで使うものは、[references/procedures.md](references/procedures.md) の「Claude Code (Cloud) で使う」に従って置く。
- プラグインに rules や `CLAUDE.md` を入れない。
- すべてのプロジェクトで使うスキル、サブエージェント、ワークフロー、出力スタイル、配色テーマは、`~/.claude/` の直下(`skills/` `agents/` `workflows/` `output-styles/` `themes/`)に置かずプラグインにする。
- プラグインを作るときは、`scaffold-plugin` スキルを使う。
