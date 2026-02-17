from __future__ import annotations

import random
from dataclasses import asdict

from .detector import FraudDetector
from .models import Transaction


def generate_transactions(n: int, seed: int = 7) -> list[Transaction]:
    random.seed(seed)
    accounts = [f"A{i:03d}" for i in range(1, 31)]
    countries = ["US", "IN", "GB", "DE", "SG"]
    txs: list[Transaction] = []

    ts = 1_700_000_000
    for i in range(n):
        src = random.choice(accounts)
        dst = random.choice(accounts)
        while dst == src:
            dst = random.choice(accounts)

        amount = max(5.0, random.gauss(120.0, 40.0))

        # Inject occasional suspicious spikes
        if random.random() < 0.08:
            amount *= random.uniform(8, 18)

        country = random.choices(countries, weights=[55, 20, 10, 10, 5], k=1)[0]
        if random.random() < 0.05:
            country = random.choice(["NG", "RU", "BR"])

        txs.append(
            Transaction(
                tx_id=f"TX{i+1:05d}",
                timestamp=ts + (i * random.randint(10, 80)),
                source_account=src,
                destination_account=dst,
                amount=round(amount, 2),
                country=country,
                device_id=f"dev-{random.randint(1, 12)}",
            )
        )

    return txs


def run_stream(txs: list[Transaction], detector: FraudDetector | None = None) -> list[dict]:
    detector = detector or FraudDetector()
    outputs: list[dict] = []

    for tx in txs:
        result = detector.process(tx)
        outputs.append(
            {
                **asdict(tx),
                **asdict(result),
            }
        )

    return outputs
