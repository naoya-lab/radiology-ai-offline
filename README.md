# radiology-ai-offline
放射線技師専用オフラインAI

## ローカル実行（試作）
Ollamaでモデルを事前取得し、~/.ollama/server.json の disable_ollama_cloud を true に設定して再起動。ログで無効化を確認し、ネット切断状態で試験する。https://github.com/ollama/ollama/blob/main/docs/faq.mdx
`python3 radiology_ai.py --model <installed-model>`
`python3 -m unittest discover -s tests -v`
知識検索はキーワード方式の試作。引用の正しさは未検証。
