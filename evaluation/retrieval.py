"""Offline retrieval metrics; evaluation questions are never indexed."""
import argparse
import json
from pathlib import Path
from statistics import mean
from app.rag import load, search

def evaluate(records, cases, k=3):
    if type(k) is not int or k < 1:
        raise ValueError("k must be positive")
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected nonempty evaluation list")
    known = {r["id"] for r in records}
    rows = []
    seen = set()
    for case in cases:
        question = case["question"]
        expected = case["expected_ids"]
        if not isinstance(question, str) or not question.strip() or question in seen:
            raise ValueError("Invalid or duplicate question")
        seen.add(question)
        if not isinstance(expected, list) or not all(isinstance(x, str) for x in expected) or len(set(expected)) != len(expected) or not set(expected) <= known:
            raise ValueError("Invalid expected IDs")
        truth = set(expected)
        ids = [r["id"] for r in search(question, records, limit=k)]
        rank = next((i for i, x in enumerate(ids, 1) if x in truth), None)
        rows.append(dict(question=question, retrieved_ids=ids,
                         recall=len(truth.intersection(ids))/len(truth) if truth else None,
                         reciprocal_rank=(1/rank if rank else 0.0) if truth else None,
                         abstained=not ids if not truth else None))
    positives = [r for r in rows if r["recall"] is not None]
    negatives = [r for r in rows if r["abstained"] is not None]
    return dict(k=k, positive_count=len(positives), negative_count=len(negatives),
                recall_at_k=mean(r["recall"] for r in positives) if positives else None,
                mrr_at_k=mean(r["reciprocal_rank"] for r in positives) if positives else None,
                abstention_rate=mean(r["abstained"] for r in negatives) if negatives else None,
                cases=rows)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", type=Path)
    parser.add_argument("--k", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(evaluate(load(), json.loads(args.cases.read_text(encoding="utf-8")), args.k), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
