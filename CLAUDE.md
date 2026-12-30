このリポジトリは、プロジェクト共通のプラグインを管理する。

ルール(`CLAUDE.md`、rules)、スキル、プラグイン、hooks や settings を追加・変更・削除する前に、`manage-config` スキル(プラグイン `config-keeper`)を使う。
スキルが使えないときは `plugins/config-keeper/skills/manage-config/SKILL.md` を読んで従う。

`references/overview.svg` の決まり:
- 凡例、タグ、項目の説明文を置かず、図の中の文字は英語にする。
- フォルダは枠で囲んで中身を入れ子で表す。線は、関係を示す矢印だけに使う。
- 横長にする。
- 線の太さは枠と矢印のそれぞれで1種類にする。破線の刻みは1種類にする。
- 差し替えるときは、`claude-rules` の同じ画像も同じファイルにする。
