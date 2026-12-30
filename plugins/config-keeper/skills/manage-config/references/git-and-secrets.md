# Git、公開、秘密情報

- 共通で使うもののリポジトリ(`claude-plugins`、`claude-rules` など)、各プロジェクト、ノートの保管庫は、別々のリポジトリにする。新しく作るプロジェクトとノートの保管庫は非公開にする。プロジェクト固有のものは共通の2つに入れない。`~/.claude` はリポジトリにしない。
- リポジトリの公開範囲を広げるのは、本人が明示したときだけ。広げる前に、全ブランチの履歴の中身と作者情報を確かめる。公開できないものがあれば、確認したファイルだけを履歴のない新しいリポジトリに写す。push とアップロードは依頼か確認の後に行う。
- どのリポジトリにも上げないもの: トークン、パスワード、API キー、秘密鍵、モデルファイル、50MB 超のファイル、端末固有のパスやユーザー名、セキュリティ上の問題になる情報(内部の URL、端末や保護の設定)、他人の著作物(利用条件で認められているものは、条件を守って入れる)。
- 個人情報(氏名、メールアドレス、住所、予定、個人の記録)は入れない。どうしても要る場合は、必要かを検討し、本人に確認してから入れる。
- 確かめる対象は、ファイルの中身、画像、ファイル名、commit の履歴と作者情報。
- アプリやスクリプトが読み込む API キーは、そのプロジェクトの `.env`(Git に入れない)に置く。rules、スキル、プラグインに書かない。秘密の値は表示せずに確かめる。
- 秘密情報が commit や公開先に入ったら、すぐ利用者に知らせ、最初に値を無効化して作り直す。履歴の書き換え(`git filter-repo` と force push)は確認の後に行う。clone、fork、GitHub のキャッシュには残る([公式](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository))。
- commit の作者と committer のメールは noreply アドレスにする。自分の commit には GitHub の Email 設定の「Keep my email addresses private」と「Block command line pushes that expose my email」を使う。過去の commit は変わらない([公式](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address))。
- public のリポジトリでは GitHub の secret scanning が無料で自動的に動く([公式](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning))。個人情報は検査して確かめる。push が検出で止まったら、bypass せずに値を取り除く。
- private から public にすると、履歴に加えて Actions の実行履歴とログも公開される。先に確かめる([公式](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility))。
- `.gitignore` の最低限: `.env*`(`.env.example` は除く)、`mcp.json`、`*.local.*`、`.venv/`、`node_modules/`、`build/`、`.cache/`、`_work/`、`_retired/`、`*.log`
- 改行コードは `.gitattributes` で固定する。
- **push の前に毎回**、対象ファイルの一覧と検査結果(秘密情報、個人情報、パス、作者情報)を利用者に示して確認を取る。検査結果には値を書き写さず、場所と種類だけを書く。
- プロジェクトの rules から、リポジトリの外を `@` で読まない。
- 共通の決まりとプラグインは、個人のファイルが取り込み先にある前提にしない。ひな形を `assets/` に置き、無ければコピーして記入する手順を書く。置き場所は次のとおり。

| 中身 | 置き場所 |
| --- | --- |
| パスワード、トークン | パスワード管理ソフト。指示ファイルには項目名だけを書く。`CLAUDE.md` と `CLAUDE.local.md` は常に読み込まれるので、値を書かない |
| アプリやスクリプトが実行時に読み込む値 | そのプロジェクトの `.env`(Git に入れない) |
| PC の事情、接続先など、そのプロジェクトで要る PC だけの情報 | そのプロジェクトの `CLAUDE.local.md`(Git に入れない。Claude Code (Cloud) には届かない)。値を出力や公開するものに書かない |
| プラグインが自分で作る状態やキャッシュ | `${CLAUDE_PLUGIN_DATA}`。更新しても残り、最後のインストールをアンインストールすると削除される(`--keep-data` で残せる) |
| プラグインが受け取る数個の値 | `plugin.json` の `userConfig`(秘密の値は `sensitive` にする) |

- GitHub などの一覧から入れたプラグインはキャッシュへのコピーから動くので、プラグインのフォルダに個人のファイルを置かない。
- そのプロジェクトだけの自分向けの指示は `CLAUDE.local.md` に書く(Git に入れない)。
