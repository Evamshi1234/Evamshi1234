# AI-Driven Behavioral and Graph Intelligence Framework for Real-Time Transaction Fraud Detection

This project provides a lightweight, extensible framework for **real-time transaction fraud detection** by combining:

1. **Behavioral Intelligence** — profile user spending behavior over time and flag sudden deviations.
2. **Graph Intelligence** — model money movement as a dynamic graph and detect suspicious structural patterns.
3. **Fusion Engine** — combine behavioral and graph risk into a unified fraud score.

## Architecture

- `BehaviorProfiler`: Tracks per-account historical metrics (amount mean/stdev, active hours, country patterns).
- `GraphProfiler`: Builds a transaction graph and computes risk indicators (new counterparties, fan-out, velocity, cycle proxy).
- `FraudDetector`: Produces a fused risk score and fraud decision for each incoming transaction in real time.
- `StreamRunner`: Demonstrates online scoring from a transaction stream.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python -m fraud_framework.main --simulate 50
```

## Example Output

Each processed transaction returns:

- `behavior_score` (0-1)
- `graph_score` (0-1)
- `risk_score` (0-1)
- `is_fraud` (boolean)
- `reasons` (human-readable explanation)

## Project Layout

```text
src/fraud_framework/
  behavioral.py
  detector.py
  graph_intelligence.py
  models.py
  stream.py
  main.py
tests/
  test_detector.py
```

## Design Notes

- The implementation is deliberately dependency-light and interpretable.
- All models are online/incremental so they can operate in streaming systems.
- You can replace internal scorers with ML models while keeping the same interfaces.

## Next Enhancements

- Add device fingerprint features.
- Add graph embeddings / GNN-based scoring.
- Integrate Kafka/Flink stream connectors.
- Persist profiles to Redis or feature stores.
