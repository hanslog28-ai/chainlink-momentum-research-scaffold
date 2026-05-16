from __future__ import annotations

from collections import deque

from .models import Direction, MomentumSignal, PriceTick


class ExampleMomentumDetector:
    """Generic detector used only to demonstrate the event-study pipeline."""

    def __init__(self, lookback_ms: int, min_move_bps: float) -> None:
        self.lookback_us = lookback_ms * 1000
        self.min_move_bps = min_move_bps
        self._ticks: deque[PriceTick] = deque()
        self._next_id = 1

    def update(self, tick: PriceTick) -> MomentumSignal | None:
        self._ticks.append(tick)
        cutoff = tick.ts_us - self.lookback_us
        while self._ticks and self._ticks[0].ts_us < cutoff:
            self._ticks.popleft()

        if len(self._ticks) < 2:
            return None

        start = self._ticks[0]
        move_bps = ((tick.price - start.price) / start.price) * 10_000.0
        if abs(move_bps) < self.min_move_bps:
            return None

        direction: Direction = "UP" if move_bps > 0 else "DOWN"
        signal = MomentumSignal(
            signal_id=f"sig-{self._next_id:06d}",
            symbol=tick.symbol,
            direction=direction,
            reference_price=tick.price,
            momentum_bps=round(move_bps, 4),
            signal_ts_us=tick.ts_us,
        )
        self._next_id += 1
        self._ticks.clear()
        return signal

