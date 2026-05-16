from __future__ import annotations

import hashlib
import time
from typing import Protocol

from .config import PredictionMarketConfig
from .models import Direction, PredictionMarketSnapshot


class PredictionMarketClient(Protocol):
    async def snapshot(self, market: str) -> PredictionMarketSnapshot:
        """Return a normalized binary market book snapshot."""


class MockPredictionMarketClient:
    """Deterministic mock used to demonstrate signal-effect records."""

    def __init__(self, config: PredictionMarketConfig) -> None:
        self.config = config

    async def snapshot(self, market: str) -> PredictionMarketSnapshot:
        seed = int(hashlib.sha256(str(time.time_ns() // 50_000_000).encode()).hexdigest(), 16)
        center = 0.50 + ((seed % 9) - 4) * 0.005
        spread = 0.02
        up_bid = max(0.01, min(0.98, center - spread / 2.0))
        up_ask = max(0.02, min(0.99, center + spread / 2.0))
        down_bid = max(0.01, min(0.98, 1.0 - up_ask))
        down_ask = max(0.02, min(0.99, 1.0 - up_bid))
        return PredictionMarketSnapshot(
            market=market,
            ts_us=time.time_ns() // 1000,
            up_bid=round(up_bid, 2),
            up_ask=round(up_ask, 2),
            down_bid=round(down_bid, 2),
            down_ask=round(down_ask, 2),
        )


def directional_move_ticks(
    before: PredictionMarketSnapshot,
    after: PredictionMarketSnapshot,
    direction: Direction,
    tick_size: float = 0.01,
) -> int:
    before_mid = before.directional_mid(direction)
    after_mid = after.directional_mid(direction)
    return round((after_mid - before_mid) / tick_size)


def build_prediction_market_client(
    config: PredictionMarketConfig,
) -> PredictionMarketClient:
    if config.provider == "mock":
        return MockPredictionMarketClient(config)
    raise ValueError(f"Unsupported prediction market provider: {config.provider}")

