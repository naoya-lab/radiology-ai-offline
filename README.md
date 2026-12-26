# radiology-ai-offline
放射線技師専用オフラインAI

## ローカル実行（試作）
Ollamaでモデルを事前取得し、~/.ollama/server.json の disable_ollama_cloud を true に設定して再起動。ログで無効化を確認し、ネット切断状態で試験する。https://github.com/ollama/ollama/blob/main/docs/faq.mdx
`python3 radiology_ai.py --model <installed-model>`
`python3 -m unittest discover -s tests -v`
知識検索はキーワード方式の試作。引用の正しさは未検証。

## テスト結果（2026-12-19）
隔離Linux環境でGitHubの対象6ファイルのblob SHA一致を確認し、単体テスト10件成功。実モデル・Mac実機の検証ではない。Ollamaのクラウド無効化は https://docs.ollama.com/faq を参照し、再起動後ログを確認する。

## 構成
[設計](docs/ARCHITECTURE.md)・[開発ルール](AGENTS.md)。実装は app/、公開知識は knowledge/、テストは tests/。従来のCLIを維持。

2026-12-21: 隔離Linuxで整理後の単体テスト11件成功（0.010秒）。主要11ファイルのblob SHA一致、構文コンパイル、旧・新CLI --help、互換import、分野横断JSON読込、重複ID拒否、履歴追記・0600権限、模擬RAG回答への出典添付を確認。直接cloneはDNS制限。Mac実機・実モデル・ネット切断・医学回答精度は未検証。

2026-12-22: Python 3.11 CI設定を追加。標準ライブラリのみ、読み取り権限、5分制限、公開コードと合成テストのみ。実行結果は未確認。参考 https://docs.github.com/en/actions/tutorials/build-and-test-code/python

知識規格: [KNOWLEDGE](docs/KNOWLEDGE.md)、[JSON Schema](schemas/knowledge-v1.schema.json)、[独立評価](evaluation/README.md)。

2026-12-22: M1・8GBを優先。知識必須項目、日付、HTTPS出典、空検索語、ID重複の軽量実行時検証と単体テストを作業ブランチに追加。完全なJSON Schema検証・意味重複検出・実機試験は未実施。CI結果確認後に統合する。

2026-12-25: 知識検証のmain統合後CI #4成功（https://github.com/naoya-lab/radiology-ai-offline/actions/runs/51432277989）。独立検索評価器を作業ブランチに追加。Recall@k、MRR@k、正解なし質問の検索棄権率を分離。新規テスト5件はCI確認待ち。医学的妥当性・実機性能は未検証。

2026-12-26: 検索評価器PR #2のCI #5成功、main統合 9f43e05。CT既存2件に対する探索的評価8問（正解あり5、なし3）を追加。既存知識を参照して作成したため独立した外部検証ではない。Python実行結果は未確認。知識追加後は正解IDを再評価する。実行: `python3 -m evaluation.retrieval evaluation/ct_baseline.json --k 3`。
