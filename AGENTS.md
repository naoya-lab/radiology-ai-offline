# 開発ルール
個人用Apple Silicon Mac専用。職場・Windows対応は対象外。
開始時に README、ROADMAP、NEXT_TASK、DEVELOPMENT_LOG と対象コードを確認。既存機能の重複実装を避ける。
app/core.py は回答制御、app/models/ はモデル接続、app/memory.py はローカル記憶、app/rag.py は検索、app/main.py はCLI。ルートのPythonファイルは互換入口のみ。
knowledge/ は公開可能な分野別JSON。IDは全分野で一意、出典・限界・確認日を必須とする。評価問題は知識と分離する。
患者情報、実DICOM、個人履歴、モデル重み、秘密情報をコミット・外部送信しない。外部APIは明示同意なしに使わない。クラウド無効化と実機切断試験が必要。
変更前後に python3 -m unittest discover -s tests -v を実行し、結果を記録。未実行は未検証と明記。大規模変更は別ブランチ、有料・破壊的・重大仕様変更は承認を求める。
README、ROADMAP、NEXT_TASK、DEVELOPMENT_LOG を整合させる。未実装のフォルダは必要時に追加する。

新規知識は docs/KNOWLEDGE.md と schemas/knowledge-v1.schema.json に従う。評価は evaluation/ に分離。臨床撮影と研究助手を同等に優先し、未実装の空フォルダは作らない。

2026-12-22: M1・8GBを優先。知識必須項目、日付、HTTPS出典、空検索語、ID重複の軽量実行時検証と単体テストを作業ブランチに追加。完全なJSON Schema検証・意味重複検出・実機試験は未実施。CI結果確認後に統合する。
