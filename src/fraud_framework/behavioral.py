from __future__ import annotations

import math
from collections import defaultdict

from .models import Transaction


class _RunningStats:
    def __init__(self) -> None:
        self.n = 0
        self.mean = 0.0
        self.m2 = 0.0

    def update(self, value: float) -> None:
        self.n += 1
        delta = value - self.mean
        self.mean += delta / self.n
        delta2 = value - self.mean
        self.m2 += delta * delta2

    @property
    def variance(self) -> float:
        return self.m2 / max(self.n - 1, 1)

    @property
    def std(self) -> float:
        return math.sqrt(max(self.variance, 1e-8))


class BehaviorProfiler:
    """Online behavioral profiling for account-level anomaly scoring."""

    def __init__(self) -> None:
        self._amount_stats: dict[str, _RunningStats] = defaultdict(_RunningStats)
        self._country_freq: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        self._hour_freq: dict[str, dict[int, int]] = defaultdict(lambda: defaultdict(int))

    @staticmethod
    def _hour_from_timestamp(ts: int) -> int:
        return (ts // 3600) % 24

    def score(self, tx: Transaction) -> tuple[float, list[str]]:
        reasons: list[str] = []
        scores: list[float] = []

        stats = self._amount_stats[tx.source_account]
        if stats.n >= 5:
            z = abs((tx.amount - stats.mean) / stats.std)
            amount_score = min(z / 5.0, 1.0)
            scores.append(amount_score)
            if z > 3.0:
                reasons.append(f"Amount deviates from historical mean (z={z:.2f})")

        countries = self._country_freq[tx.source_account]
        total_country_obs = sum(countries.values())
        if total_country_obs >= 5:
            country_ratio = countries[tx.country] / total_country_obs
            country_score = 1.0 - country_ratio
            scores.append(country_score)
            if country_ratio < 0.05:
                reasons.append(f"Rare country for source account: {tx.country}")

        hour = self._hour_from_timestamp(tx.timestamp)
        hours = self._hour_freq[tx.source_account]
        total_hour_obs = sum(hours.values())
        if total_hour_obs >= 5:
            hour_ratio = hours[hour] / total_hour_obs
            hour_score = 1.0 - hour_ratio
            scores.append(hour_score)
            if hour_ratio < 0.05:
                reasons.append(f"Unusual transaction hour: {hour}")

        behavior_score = sum(scores) / len(scores) if scores else 0.0
        return behavior_score, reasons

    def update(self, tx: Transaction) -> None:
        self._amount_stats[tx.source_account].update(tx.amount)
        self._country_freq[tx.source_account][tx.country] += 1
        hour = self._hour_from_timestamp(tx.timestamp)
        self._hour_freq[tx.source_account][hour] += 1
