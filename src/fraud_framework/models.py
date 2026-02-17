from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Transaction:
    tx_id: str
    timestamp: int
    source_account: str
    destination_account: str
    amount: float
    country: str
    device_id: str = "unknown"


@dataclass(slots=True)
class DetectionResult:
    tx_id: str
    behavior_score: float
    graph_score: float
    risk_score: float
    is_fraud: bool
    reasons: list[str] = field(default_factory=list)
