# 独立評価
knowledge/ から分離し、RAGの検索対象に含めない。臨床撮影・研究・物理・安全の評価を分ける。合成質問、期待する根拠ID、必須論点、禁止される誤答、採点基準を記録する。患者情報や実DICOMは登録しない。評価問題を知識登録や追加学習に流用しない。検索評価と生成回答評価を分離し、実モデル・Mac実測の結果を別記する。評価データと実行器は今後追加する。

## 検索評価器
`python3 -m evaluation.retrieval evaluation/<cases.json> --k 3`。JSONは question と expected_ids（知識IDの配列）を持つオブジェクトの配列。空配列は正解なし。Recallは全正解ID数を分母とし、MRRは最初の正解順位の逆数（未取得0）。正解なしは別に棄権率を集計。評価器は検索のみで回答生成・通信なし。参考 https://nlp.stanford.edu/IR-book/pdf/08eval.pdf と https://doi.org/10.1561/1500000061 。実際の独立医学評価データは未整備。
