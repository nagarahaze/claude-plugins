# 作る、直す、共通化する、片付ける

## 共通の決まりの読み込み
共通の決まりを `claude-rules` で管理している場合、`~/.claude/CLAUDE.md` に次の2行を書く(パスは置き場所に合わせる)。自分だけの決まりや情報は `~/Documents/Claude/Local/` のファイルに書き、無ければ作る(ひな形は `claude-rules` の `assets/user/` と `assets/local/`)。管理していない場合は、決まりを直接書く。

```
@~/Documents/Claude/Projects/claude-rules/user/CLAUDE.md
@~/Documents/Claude/Local/個人の決まり.md
```

## 作る
1. まず使うプロジェクトに置く(`CLAUDE.md`、`paths` 付きの `.claude/rules/`、`.claude/skills/` のいずれか)。
2. 実際の依頼を1回試し、効くことを確かめる。試せないときは未確認と伝える。

## 直す
1. 正本を直す。写しがあれば、写しも同じ内容にする(例: `create-plugin` はプラグインの作り方の写しを持つ)。
2. 食い違う記述がほかにないか探す。

## 共通化する
1. 2つ目のプロジェクトで必要になったら共通へ移す。
2. `CLAUDE.md` の決まりは `claude-rules` の `user/CLAUDE.md` へ、スキルは `claude-plugins` の `plugins/` のプラグインへ移す。プロジェクト固有のものは、そのプロジェクトのリポジトリに残す。
3. 元は片付ける(下の手順)。二重に残さない。

## 片付ける
1. すぐには削除せず、`_retired/<YYYY-MM-DD>/` に元のフォルダ構成で移す。退避するファイル名は `CLAUDE.md` や `SKILL.md` のままにしない(読み込まれないように末尾に `.old` を付ける)。
2. プラグインは `.claude-plugin/marketplace.json` の一覧からも外す。
3. 戻し方(移した先と元の場所)を伝える。

## プラグインの追加と使い始め
1. `plugins/<plugin-name>/` に作り、`marketplace.json` の `plugins` に追記する。
2. `claude plugin validate ./plugins/<plugin-name>` と `claude plugin validate .` を実行する。
3. 使い始めるとき(ユーザー設定が変わる): 一覧を追加し(公開したリポジトリは `claude plugin marketplace add nagarahaze/claude-plugins`、手元で開発中は `claude plugin marketplace add ./`)、 `claude plugin install <plugin-name>@work-plugins`
4. 全体で有効にするのは汎用のものだけ。分野別は使うプロジェクトの `.claude/settings.json` で有効にする。
