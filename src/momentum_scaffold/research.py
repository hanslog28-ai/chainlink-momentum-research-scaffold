from __future__ import annotations

import asyncio

from .data_streams import MarketDataProvider
from .models import HorizonSnapshot, MomentumSignal, SignalEffect
from .prediction_market import PredictionMarketClient, directional_move_ticks
from .recorder import JsonlRecorder
from .signals import ExampleMomentumDetector


class MomentumResearchRunner:
    def __init__(
        self,
        data_provider: MarketDataProvider,
        market_client: PredictionMarketClient,
        detector: ExampleMomentumDetector,
        recorder: JsonlRecorder,
        market: str,
        post_signal_horizons_ms: list[int],
    ) -> None:
        self.data_provider = data_provider
        self.market_client = market_client
        self.detector = detector
        self.recorder = recorder
        self.market = market
        self.post_signal_horizons_ms = sorted(post_signal_horizons_ms)

    async def run(self) -> int:
        recorded = 0
        async for tick in self.data_provider.stream_ticks():
            signal = self.detector.update(tick)
            if signal is None:
                continue
            effect = await self._measure_signal_effect(signal)
            self.recorder.write(effect.to_dict())
            recorded += 1
        return recorded

    async def _measure_signal_effect(self, signal: MomentumSignal) -> SignalEffect:
        pre = await self.market_client.snapshot(self.market)
        post: list[HorizonSnapshot] = []
        max_move = 0
        first_move_ms: int | None = None

        previous_horizon = 0
        for horizon_ms in self.post_signal_horizons_ms:
            await asyncio.sleep(max(0, horizon_ms - previous_horizon) / 1000.0)
            previous_horizon = horizon_ms
            snapshot = await self.market_client.snapshot(self.market)
            move_ticks = directional_move_ticks(pre, snapshot, signal.direction)
            if move_ticks > 0 and first_move_ms is None:
                first_move_ms = horizon_ms
            max_move = max(max_move, move_ticks)
            post.append(HorizonSnapshot(horizon_ms=horizon_ms, snapshot=snapshot))

        return SignalEffect(
            signal=signal,
            pre_snapshot=pre,
            post_snapshots=post,
            direction_correct=max_move > 0,
            move_start_delay_ms=first_move_ms,
            max_directional_move_ticks=max_move,
        )

