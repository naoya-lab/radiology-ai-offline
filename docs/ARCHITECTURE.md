# 構成
CLI → app.core → app.rag / app.models.ollama。任意保存は app.memory。知識は knowledge/ 以下のJSONを再帰読込し、全体でID重複を検査する。個人履歴は従来の ~/Library/Application Support/RadiologyAI/history.sqlite3 に保持。モデル交換、UI、埋め込み、DICOM、更新機能は未実装。

将来の責任分離: app/clinical/（撮影相談）、app/research/（研究助手）、app/calculations/（再現可能な計算）、app/dicom/、app/ui/、app/updater/ は実装時に追加。schemas/ は規格、evaluation/ は独立評価、knowledge/ は検索対象のみ。個人データはリポジトリ外。既存CLIと履歴保存先は維持。
