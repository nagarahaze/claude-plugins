---
name: example-skill
description: （何をするか）を行う。（どんな依頼・場面）のときに使う。
---

# スキル名

## 手順
1. 入力を確認する。Python の有無を確かめる(Windows は `py --version` か `python --version`、macOS と Linux は `python3 --version` か `python --version`。どれもバージョンが表示されなければ「ない」と扱う)。ない場合は入手先(<https://www.python.org/downloads/>)を案内して、Python を使う手順を止める。勝手にインストールせず、別の言語で書き直さない。利用者が入れた後は、アプリや端末を開き直してもらって確かめ直す。Python を使わない作業は続けてよい。
2. 手順1で使えたコマンド(`py`、`python`、`python3`)で `${CLAUDE_SKILL_DIR}/scripts/example.py` を実行する。
3. `assets/output-template.md` の形で結果をまとめる。

## 必要なときに読む資料
- 詳しい基準: [references/guide.md](references/guide.md)

## 完了の確認
- （何が満たされたら終わりか）
