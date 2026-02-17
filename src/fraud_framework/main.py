from __future__ import annotations

import argparse
import json

from .stream import generate_transactions, run_stream


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AI-Driven Behavioral and Graph Intelligence Framework for Real-Time Fraud Detection"
    )
    parser.add_argument("--simulate", type=int, default=30, help="Number of synthetic transactions to process")
    args = parser.parse_args()

    transactions = generate_transactions(args.simulate)
    results = run_stream(transactions)

    fraud_count = sum(1 for r in results if r["is_fraud"])
    print(f"Processed: {len(results)} | Flagged fraud: {fraud_count}")

    preview = results[: min(5, len(results))]
    print(json.dumps(preview, indent=2))


if __name__ == "__main__":
    main()
