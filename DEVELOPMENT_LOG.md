# 2026-12-16
初期CLI、SQLite任意保存、固定ループバック接続、プロキシ・リダイレクト拒否、クラウド名拒否の暫定対策、単体テストを作成。Ollama側のクラウド無効化が別途必須。モデル名チェックだけでは完全オフラインを保証しない。実機・回答精度・テスト実行は未確認。参考: https://github.com/ollama/ollama/blob/main/docs/faq.mdx および https://github.com/ollama/ollama/blob/main/docs/api/introduction.mdx

# 2026-12-17
TG233に基づく2件の知識、NFKC日本語キーワード検索、回答への参照資料追加と一致なし表示を実装。テスト5件追加、既存テスト1件修正。テスト実行・Mac実測は未完了。Ollamaクラウド無効化手順をREADMEに追記。インストール済みモデル照合は未実装。参考 https://doi.org/10.1002/mp.13763
