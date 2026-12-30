---
name: manage-config
description: rules、CLAUDE.md、スキル、プラグイン、hooks、settings.json を追加・変更・移動・削除する前に使う。「この決まりを覚えて」「ルールにして」「スキルにして」「共通にして」「これはどこに書く?」と頼まれたときに、置き場所と手順を決める。
---

# Claude への指示を管理する

## 手順
1. 同じ内容や食い違う内容がないか、ルールとスキル全体を探す。同じ内容があれば新しく作らず、それを直す。食い違いは合わせる。
2. 下の表で種類と場所を決める。
3. [references/procedures.md](references/procedures.md) の手順で、追加・変更・共通化・片付けをする。名前や書き方は [references/writing.md](references/writing.md)、Git や公開に関わるときは [references/git-and-secrets.md](references/git-and-secrets.md) を読む。
4. 何をどこに書いたかと、未確認のことを伝える。

インストール、ユーザー設定(`~/.claude`)の変更、commit、push、削除は、頼まれるまでしない。

## リポジトリの分け方
| リポジトリ | 場所 | 中身 |
| --- | --- | --- |
| `claude-plugins`(共通) | `plugins/` | プラグイン本体 |
| `claude-plugins`(共通) | `.claude-plugin/marketplace.json` | プラグインの一覧 |
| `claude-rules`(共通) | `user/` | 共通の決まり |
| `claude-rules`(共通) | `rules/` | テーマ別の共通の決まり |
| `claude-rules`(共通) | `assets/` | ひな形 |
| `claude-rules`(共通) | `references/` | 決めた理由などの資料 |
| 各プロジェクト | `.claude/` | そのプロジェクト固有の決まり、スキル、設定 |
| 各プロジェクト | `references/` | そのプロジェクトの資料 |

共通の2つは `~/Claude/Projects/` の下の同じ名前のフォルダに置く。`~/.claude` は Claude の読み込み場所で、リポジトリにしない。セキュリティに関わる情報(ユーザーID、パスワード、サーバーの接続先など)で Git で管理できないものと、その PC だけの事情は `~/Claude/Local/` に置く(それ以外の決まりは Git で管理する)。プロジェクトのひな形は `claude-rules` の `assets/project/`。フォルダの構成と名前は [references/structure.md](references/structure.md)。GitHub のリポジトリの作成は、頼まれるまでしない。

共通の決まりのリポジトリ(`claude-rules`)がない環境では、共通の決まりは `~/.claude/CLAUDE.md` に直接書き、ひな形や資料の置き場は利用者に確かめる。

## どこに書くか
| 種類 | 共通の置き場所 | プロジェクトの置き場所 | 書くこと | 作る時 |
| --- | --- | --- | --- | --- |
| `CLAUDE.md` | `claude-rules` の `user/CLAUDE.md`(`~/.claude/CLAUDE.md` から `@` の行で読み込む) | `<プロジェクト>/CLAUDE.md` | 毎回読むこと。前提、目的、実行と検査のコマンド、常に守る決まり | 毎回同じことを伝えたとき |
| rules | `claude-rules` の `rules/<分類>/`(使う分類だけを `~/.claude/rules/` へリンク) | `.claude/rules/<テーマ>.md`、共通の分類を使う場合は `.claude/rules/<分類>/`(写し) | テーマごとに分ける決まり。`paths` の有無は [references/writing.md](references/writing.md) で決める | テーマを分けて管理したいとき、ファイルの種類で限りたいとき |
| skills | プラグインにする | `.claude/skills/<name>/` | 繰り返す手順 | 同じ手順を2回頼んだとき |
| plugins | `claude-plugins` の `plugins/` | 有効化は `.claude/settings.json` | 共通で使うスキルや hooks | 2つ目のプロジェクトで必要になったとき |
| サブエージェント、出力スタイル、ワークフロー、配色テーマ | プラグインにする | `.claude/agents/` `.claude/output-styles/` `.claude/workflows/`(配色テーマはプラグインだけで持つ) | 役割を任せる、回答の形式を変える、多数のサブエージェントを回す、配色。書き方は [references/writing.md](references/writing.md) | スキルでは足りないとき |
| hooks、権限(settings) | プラグインの作業に必要な hooks だけ、そのプラグインに入れる。ほかの共通の hooks と権限は作らず、相談する | `.claude/settings.json` | 必ず止める、必ず実行すること | rules では守りきれないとき |
| 決めた理由 | `claude-rules` の `references/` | `references/` | 決めた理由。rules には結論だけ(経緯は Git の履歴か作業用のメモ) | 方針を決めたとき |

## 守ること
- 正本は1か所。共通の決まりをプロジェクトの `CLAUDE.md` に書き写さない。違う扱いは「このプロジェクトでは〜」と書く。
- プロジェクトに写す共通の決まりは rules の分類だけで、フォルダごと写す。直すのは正本で、直したら写し直す。
- クラウドのセッションには PC の `~/.claude` が持ち込まれない。そこで要る共通の決まりは rules の分類にして `.claude/rules/<分類>/` へ写し、プロジェクト固有の決まりは `CLAUDE.md` か `.claude/rules/` に書く。
- プラグインも、PC の設定で有効にしただけではクラウドで使えない。クラウドで要るスキルやサブエージェントは、そのプロジェクトの `.claude/skills/` `.claude/agents/` に置く(claude.ai で有効にしたスキルはクラウドでも使える)。共通のものを写した場合も、直すのは正本で、写し直す。
- 利用者がすべてのプロジェクト向けと示したものは、最初から共通の置き場所に書く。それ以外は、まず使うプロジェクトに置く。
- プラグインに rules や `CLAUDE.md` を入れない。
- すべてのプロジェクトで使うスキル、サブエージェント、ワークフロー、出力スタイル、配色テーマは `claude-plugins` のプラグインに置き、`~/.claude/` の直下(`skills/` `agents/` `workflows/` `output-styles/` `themes/`)には置かない。
- プラグインを作るときは、`scaffold-plugin` スキルを使う。
