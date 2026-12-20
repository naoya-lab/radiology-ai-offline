# 構成
CLI → app.core → app.rag / app.models.ollama。任意保存は app.memory。知識は knowledge/ 以下のJSONを再帰読込し、全体でID重複を検査する。個人履歴は従来の ~/Library/Application Support/RadiologyAI/history.sqlite3 に保持。モデル交換、UI、埋め込み、DICOM、更新機能は未実装。
