# claude-plugins

> 作者が自分用に作ったプラグインです。ほかの環境で期待どおりに動くことや、Claude の作業結果が改善することは保証しません。取り込む前に内容を確認してください。

プロジェクト共通で使う Claude Code のプラグインです。このリポジトリだけで使えます。

| プラグイン | 内容 |
| --- | --- |
| `config-keeper` | rules、skills、plugins などの管理と点検 |
| `plugin-maker` | 決まりに沿ったプラグインを作る |
| `dev-flow` | 質問、仕様、分割、検査の順に開発を進める |

![全体図。Claude が読むファイルの場所と読まれる時期、claude-rules、claude-plugins との関係](references/overview.svg)

## 前提となるソフト
インストールは自分で行います。確認コマンドは PowerShell、zsh、bash で共通です。

| ソフト | 何に使うか | 区分 | 有無の確認 | 入手先 |
| --- | --- | --- | --- | --- |
| Git | GitHub の一覧の追加と更新(Claude Code が使う) | 必須 | `git --version` | https://git-scm.com/downloads |
| Claude Code(`claude` コマンド) | プラグインの追加と利用 | 必須 | `claude --version` | https://code.claude.com/docs/en/setup |

このリポジトリのプラグインは、ほかに追加のソフトを使いません。スクリプトを持つプラグインは Python にそろえ、その README に前提として書きます。Python がないときは、スキルが入手先(<https://www.python.org/downloads/>)を案内して止まり、勝手にインストールしません。入れた後はアプリや端末を開き直してください。各プラグインの `README.md` にも書いています。

## 使い方
clone は要りません。Claude Code に GitHub のリポジトリを一覧(marketplace)として追加します。コマンドは Windows(PowerShell)、macOS(zsh)、Linux(bash)で同じです。ユーザー設定(`~/.claude`)が変わります。

追加と更新で認証が必要な場合は、先に GitHub の認証を済ませます。HTTPS なら `gh auth login` と `gh auth setup-git`([GitHub CLI](https://cli.github.com/))、SSH ならパスフレーズの入力なしで使える鍵を用意します。自動更新も、保存した同じ認証を使います。

`claude` が見つからない場合は、`claude` の代わりに次を入力します。

| 環境 | 入力 |
| --- | --- |
| Windows(PowerShell) | `& "$HOME\.local\bin\claude.exe"` |
| macOS(zsh)、Linux(bash) | `"$HOME/.local/bin/claude"` |

1. 一覧を追加します。
   ```
   claude plugin marketplace add nagarahaze/claude-plugins
   ```
   SSH の接続エラーが出る場合は、`https://github.com/nagarahaze/claude-plugins.git` を指定します。
2. 使うプラグインを入れます。
   ```
   claude plugin install config-keeper@work-plugins
   ```
   ```
   claude plugin install plugin-maker@work-plugins
   ```
   ```
   claude plugin install dev-flow@work-plugins
   ```
3. `@work-plugins` の付いた行があることを確かめ、Claude を開き直します。
   ```
   claude plugin list
   ```

ターミナルの Claude Code の中では、`/plugin marketplace add nagarahaze/claude-plugins`、`/plugin install <name>@work-plugins` でも同じ操作ができます。

### いつ読まれるか
| 時期 | 読まれるもの |
| --- | --- |
| セッションの開始時 | 有効なプラグインの、スキルの名前と説明 |
| スキルを使うとき | `SKILL.md` の本文。続けて、必要な `references/` と `assets/` |

### 更新
```
claude plugin marketplace update work-plugins
```
```
claude plugin update config-keeper@work-plugins
```
2つめは入れているプラグインごとに実行し、Claude を開き直します。`/plugin` の Marketplaces タブで、自動更新を有効にすることもできます。

### 外し方
- 一時的に止める: `claude plugin disable <name>@work-plugins`(戻すのは `enable`)
- 1つ外す: `claude plugin uninstall <name>@work-plugins`
- すべて外す: `claude plugin marketplace remove work-plugins`(この一覧から入れたプラグインも外れ、保存した設定も消えます)

## 中身を編集する人向け
clone して、手元のフォルダを一覧として追加します。GitHub から追加した `work-plugins` がある場合は、先に外します。
```
git clone https://github.com/nagarahaze/claude-plugins "$HOME/Claude/Projects/claude-plugins"
```
```
cd "$HOME/Claude/Projects/claude-plugins"
```
```
claude plugin marketplace add ./
```
このフォルダがプラグインの読み込み元になります。移動や削除の前に一覧を外します。編集を取り込むときは、上の「更新」を実行します。インストールせずに試す場合は `claude --plugin-dir ./plugins/<plugin-name>` を使います。

## 確認した範囲
Windows の Claude Code 2.1.357 で、一時的な設定フォルダを使って確かめました。手元のフォルダを使った追加、インストール、一覧、更新、アンインストール、一覧の削除と、GitHub からの追加、3つのプラグインのインストール、一覧の更新は動きました。**GitHub から入れたプラグインの `plugin update`、macOS と Linux、`disable` と `enable`、`/plugin` での操作、デスクトップアプリで読み込まれることは未確認です。**

## 構成
区分は、標準(公式の仕様にある)、慣例(広く使う名前)、独自(このリポジトリで決めた)です。

| 場所 | 区分 | 内容 |
| --- | --- | --- |
| `.claude-plugin/marketplace.json` | 標準 | プラグインの一覧(名前 `work-plugins`) |
| `plugins/` | 慣例 | プラグインを並べるフォルダ |
| └ `<name>/` | 慣例 | プラグイン本体 |
| `references/` | 独自 | 資料。`overview.svg` は全体図(アイコンの一部は [primer/octicons](https://github.com/primer/octicons)、MIT) |
| `CLAUDE.md` | 標準 | このリポジトリで作業するときの決まり |
| `README.md` | 慣例 | 説明 |
| `.gitignore` `.gitattributes` | 慣例 | Git の設定 |

プラグイン、スキル、プロジェクト、ユーザー側の標準の構成すべてと、独自の名前は [structure.md](plugins/config-keeper/skills/manage-config/references/structure.md) にあります。

## 名前、アップロード、追加の決まり
- Git、公開、秘密情報: [git-and-secrets.md](plugins/config-keeper/skills/manage-config/references/git-and-secrets.md)
- 追加と片付けの手順: [procedures.md](plugins/config-keeper/skills/manage-config/references/procedures.md)
- 書き方: [writing.md](plugins/config-keeper/skills/manage-config/references/writing.md)
