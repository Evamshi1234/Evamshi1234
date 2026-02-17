from fraud_framework.detector import FraudDetector
from fraud_framework.models import Transaction


def test_detector_emits_reasonable_scores() -> None:
    detector = FraudDetector(threshold=0.60)

    # Warm-up profile
    for i in range(15):
        tx = Transaction(
            tx_id=f"warm-{i}",
            timestamp=1_700_000_000 + i * 120,
            source_account="A001",
            destination_account=f"A{100+i}",
            amount=100 + (i % 5),
            country="US",
        )
        detector.process(tx)

    suspicious = Transaction(
        tx_id="sus-1",
        timestamp=1_700_005_000,
        source_account="A001",
        destination_account="A999",
        amount=5_000,
        country="NG",
    )

    result = detector.process(suspicious)
    assert 0.0 <= result.behavior_score <= 1.0
    assert 0.0 <= result.graph_score <= 1.0
    assert 0.0 <= result.risk_score <= 1.0
    assert isinstance(result.reasons, list)
