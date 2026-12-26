# 2026-12-16
初期CLI、SQLite任意保存、固定ループバック接続、プロキシ・リダイレクト拒否、クラウド名拒否の暫定対策、単体テストを作成。Ollama側のクラウド無効化が別途必須。モデル名チェックだけでは完全オフラインを保証しない。実機・回答精度・テスト実行は未確認。参考: https://github.com/ollama/ollama/blob/main/docs/faq.mdx および https://github.com/ollama/ollama/blob/main/docs/api/introduction.mdx

# 2026-12-17
TG233に基づく2件の知識、NFKC日本語キーワード検索、回答への参照資料追加と一致なし表示を実装。テスト5件追加、既存テスト1件修正。テスト実行・Mac実測は未完了。Ollamaクラウド無効化手順をREADMEに追記。インストール済みモデル照合は未実装。参考 https://doi.org/10.1002/mp.13763

# 2026-12-19
GitHubから取得したPython 5ファイルとknowledge.jsonを隔離Linux環境に再現し、全6ファイルのGit blob SHA一致を確認。python -m unittest discover -s tests -v: 10件成功、失敗0（0.012秒）。直接cloneはDNS制限で不可。Ollama実機推論・Mac・ネット切断試験は未実施。公式FAQ https://docs.ollama.com/faq を確認。クラウド無効化設定とログ確認が必要。知識追加なし。

# 2026-12-21 構成整理
モデル接続、回答制御、記憶、検索、CLIを分離。知識をCTフォルダへ移動。互換入口を維持。作業ブランチで検証予定。

2026-12-21: 隔離Linuxで整理後の単体テスト11件成功（0.010秒）。主要11ファイルのblob SHA一致、構文コンパイル、旧・新CLI --help、互換import、分野横断JSON読込、重複ID拒否、履歴追記・0600権限、模擬RAG回答への出典添付を確認。直接cloneはDNS制限。Mac実機・実モデル・ネット切断・医学回答精度は未検証。

2026-12-22: Python 3.11 CI設定を追加。標準ライブラリのみ、読み取り権限、5分制限、公開コードと合成テストのみ。実行結果は未確認。参考 https://docs.github.com/en/actions/tutorials/build-and-test-code/python

2026-12-22: 知識v1 JSON Schema、収録規則、独立評価方針、将来の責任分離を追加。既存コードと知識は変更しない。実行時スキーマ検証とテストは未実施。

2026-12-22: M1・8GBを優先。知識必須項目、日付、HTTPS出典、空検索語、ID重複の軽量実行時検証と単体テストを作業ブランチに追加。完全なJSON Schema検証・意味重複検出・実機試験は未実施。CI結果確認後に統合する。

2026-12-25: 知識検証のmain統合後CI #4成功（https://github.com/naoya-lab/radiology-ai-offline/actions/runs/51432277989）。独立検索評価器を作業ブランチに追加。Recall@k、MRR@k、正解なし質問の検索棄権率を分離。新規テスト5件はCI確認待ち。医学的妥当性・実機性能は未検証。

2026-12-26: 検索評価器PR #2のCI #5成功、main統合 9f43e05。CT既存2件に対する探索的評価8問（正解あり5、なし3）を追加。既存知識を参照して作成したため独立した外部検証ではない。Python実行結果は未確認。知識追加後は正解IDを再評価する。実行: `python3 -m evaluation.retrieval evaluation/ct_baseline.json --k 3`。
