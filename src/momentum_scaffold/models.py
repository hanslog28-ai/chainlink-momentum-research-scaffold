from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Literal


Direction = Literal["UP", "DOWN"]


@dataclass(frozen=True)
class PriceTick:
    symbol: str
    price: float
    ts_us: int
    source: str

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class MomentumSignal:
    signal_id: str
    symbol: str
    direction: Direction
    reference_price: float
    momentum_bps: float
    signal_ts_us: int

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class PredictionMarketSnapshot:
    market: str
    ts_us: int
    up_bid: float
    up_ask: float
    down_bid: float
    down_ask: float

    @property
    def up_mid(self) -> float:
        return (self.up_bid + self.up_ask) / 2.0

    @property
    def down_mid(self) -> float:
        return (self.down_bid + self.down_ask) / 2.0

    def directional_mid(self, direction: Direction) -> float:
        return self.up_mid if direction == "UP" else self.down_mid

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class HorizonSnapshot:
    horizon_ms: int
    snapshot: PredictionMarketSnapshot

    def to_dict(self) -> dict:
        return {
            "horizon_ms": self.horizon_ms,
            "snapshot": self.snapshot.to_dict(),
        }


@dataclass(frozen=True)
class SignalEffect:
    signal: MomentumSignal
    pre_snapshot: PredictionMarketSnapshot
    post_snapshots: list[HorizonSnapshot]
    direction_correct: bool
    move_start_delay_ms: int | None
    max_directional_move_ticks: int

    def to_dict(self) -> dict:
        return {
            "type": "signal_effect",
            **self.signal.to_dict(),
            "pre_snapshot": self.pre_snapshot.to_dict(),
            "post_snapshots": [item.to_dict() for item in self.post_snapshots],
            "direction_correct": self.direction_correct,
            "move_start_delay_ms": self.move_start_delay_ms,
            "max_directional_move_ticks": self.max_directional_move_ticks,
        }

