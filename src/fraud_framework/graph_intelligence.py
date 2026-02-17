from __future__ import annotations

from collections import defaultdict, deque

from .models import Transaction


class GraphProfiler:
    """Streaming graph features for anti-fraud scoring."""

    def __init__(self, window_size: int = 200) -> None:
        self._out_neighbors: dict[str, set[str]] = defaultdict(set)
        self._in_neighbors: dict[str, set[str]] = defaultdict(set)
        self._recent_edges: deque[tuple[str, str]] = deque(maxlen=window_size)
        self._recent_src: deque[str] = deque(maxlen=window_size)

    def score(self, tx: Transaction) -> tuple[float, list[str]]:
        reasons: list[str] = []
        scores: list[float] = []

        src, dst = tx.source_account, tx.destination_account

        # 1) New counterparty risk
        is_new_counterparty = dst not in self._out_neighbors[src]
        new_counterparty_score = 1.0 if is_new_counterparty else 0.1
        scores.append(new_counterparty_score)
        if is_new_counterparty:
            reasons.append("New destination account for source")

        # 2) Fan-out risk: too many distinct recipients from one source
        fanout = len(self._out_neighbors[src])
        fanout_score = min(fanout / 20.0, 1.0)
        scores.append(fanout_score)
        if fanout >= 10:
            reasons.append(f"High source fan-out ({fanout} destinations)")

        # 3) Bidirectional edge existence can indicate mule movement pattern
        reciprocal = src in self._out_neighbors[dst]
        reciprocal_score = 0.7 if reciprocal else 0.0
        scores.append(reciprocal_score)
        if reciprocal:
            reasons.append("Reciprocal transfer relationship detected")

        # 4) Short-term source burstiness
        src_recent_count = sum(1 for s in self._recent_src if s == src)
        burst_score = min(src_recent_count / 10.0, 1.0)
        scores.append(burst_score)
        if src_recent_count >= 5:
            reasons.append("Source account shows bursty activity")

        graph_score = sum(scores) / len(scores)
        return graph_score, reasons

    def update(self, tx: Transaction) -> None:
        src, dst = tx.source_account, tx.destination_account
        self._out_neighbors[src].add(dst)
        self._in_neighbors[dst].add(src)
        self._recent_edges.append((src, dst))
        self._recent_src.append(src)
