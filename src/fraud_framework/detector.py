from __future__ import annotations

from .behavioral import BehaviorProfiler
from .graph_intelligence import GraphProfiler
from .models import DetectionResult, Transaction


class FraudDetector:
    """Fuses behavior and graph intelligence to classify fraud risk in real time."""

    def __init__(self, behavior_weight: float = 0.55, graph_weight: float = 0.45, threshold: float = 0.65) -> None:
        if abs((behavior_weight + graph_weight) - 1.0) > 1e-9:
            raise ValueError("behavior_weight + graph_weight must equal 1.0")

        self.behavior = BehaviorProfiler()
        self.graph = GraphProfiler()
        self.behavior_weight = behavior_weight
        self.graph_weight = graph_weight
        self.threshold = threshold

    def process(self, tx: Transaction) -> DetectionResult:
        behavior_score, behavior_reasons = self.behavior.score(tx)
        graph_score, graph_reasons = self.graph.score(tx)

        risk_score = (behavior_score * self.behavior_weight) + (graph_score * self.graph_weight)
        is_fraud = risk_score >= self.threshold

        result = DetectionResult(
            tx_id=tx.tx_id,
            behavior_score=behavior_score,
            graph_score=graph_score,
            risk_score=risk_score,
            is_fraud=is_fraud,
            reasons=[*behavior_reasons, *graph_reasons],
        )

        self.behavior.update(tx)
        self.graph.update(tx)
        return result
