from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataConfig:
    provider: str
    symbol: str
    max_ticks: int
    tick_interval_ms: int


@dataclass(frozen=True)
class ChainlinkConfig:
    feed_id: str
    endpoint: str
    api_key_env: str


@dataclass(frozen=True)
class PredictionMarketConfig:
    provider: str
    market: str


@dataclass(frozen=True)
class ResearchConfig:
    output_path: Path
    lookback_ms: int
    example_min_move_bps: float
    post_signal_horizons_ms: list[int]


@dataclass(frozen=True)
class AppConfig:
    data: DataConfig
    chainlink: ChainlinkConfig
    prediction_market: PredictionMarketConfig
    research: ResearchConfig


def load_config(path: str | Path) -> AppConfig:
    cfg_path = Path(path)
    raw = tomllib.loads(cfg_path.read_text(encoding="utf-8"))

    return AppConfig(
        data=DataConfig(
            provider=raw["data"].get("provider", "mock"),
            symbol=raw["data"].get("symbol", "BTC/USD"),
            max_ticks=int(raw["data"].get("max_ticks", 300)),
            tick_interval_ms=int(raw["data"].get("tick_interval_ms", 50)),
        ),
        chainlink=ChainlinkConfig(
            feed_id=raw["chainlink"].get("feed_id", ""),
            endpoint=raw["chainlink"].get("endpoint", ""),
            api_key_env=raw["chainlink"].get(
                "api_key_env",
                "CHAINLINK_DATA_STREAMS_API_KEY",
            ),
        ),
        prediction_market=PredictionMarketConfig(
            provider=raw["prediction_market"].get("provider", "mock"),
            market=raw["prediction_market"].get("market", "btc-5m-binary"),
        ),
        research=ResearchConfig(
            output_path=Path(raw["research"].get("output_path", "runs/demo.jsonl")),
            lookback_ms=int(raw["research"].get("lookback_ms", 1000)),
            example_min_move_bps=float(raw["research"].get("example_min_move_bps", 4.0)),
            post_signal_horizons_ms=[
                int(x) for x in raw["research"].get("post_signal_horizons_ms", [])
            ],
        ),
    )

