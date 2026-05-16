from __future__ import annotations

import math
import time
from collections.abc import AsyncIterator
from typing import Protocol

from .config import ChainlinkConfig, DataConfig
from .models import PriceTick


class MarketDataProvider(Protocol):
    async def stream_ticks(self) -> AsyncIterator[PriceTick]:
        """Yield normalized reference price ticks."""


class MockPriceStream:
    """Deterministic synthetic BTC/USD stream for local demos."""

    def __init__(self, config: DataConfig) -> None:
        self.config = config

    async def stream_ticks(self) -> AsyncIterator[PriceTick]:
        base = 65000.0
        for idx in range(self.config.max_ticks):
            wave = math.sin(idx / 7.0) * 18.0
            pulse = 35.0 if idx in {70, 71, 72, 160, 161} else 0.0
            price = base + wave + pulse + idx * 0.03
            yield PriceTick(
                symbol=self.config.symbol,
                price=round(price, 2),
                ts_us=time.time_ns() // 1000,
                source="mock",
            )


class ChainlinkDataStreamsClient:
    """Placeholder for the approved Chainlink Data Streams integration."""

    def __init__(self, data_config: DataConfig, chainlink_config: ChainlinkConfig) -> None:
        self.data_config = data_config
        self.chainlink_config = chainlink_config

    async def stream_ticks(self) -> AsyncIterator[PriceTick]:
        raise NotImplementedError(
            "Wire this method to the official Chainlink Data Streams client flow."
        )


def build_market_data_provider(
    data_config: DataConfig,
    chainlink_config: ChainlinkConfig,
) -> MarketDataProvider:
    if data_config.provider == "mock":
        return MockPriceStream(data_config)
    if data_config.provider == "chainlink":
        return ChainlinkDataStreamsClient(data_config, chainlink_config)
    raise ValueError(f"Unsupported data provider: {data_config.provider}")

