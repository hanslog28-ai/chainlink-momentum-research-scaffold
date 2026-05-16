from __future__ import annotations

import argparse
import asyncio

from .config import load_config
from .data_streams import build_market_data_provider
from .prediction_market import build_prediction_market_client
from .recorder import JsonlRecorder
from .research import MomentumResearchRunner
from .signals import ExampleMomentumDetector


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the momentum research scaffold.")
    parser.add_argument(
        "--config",
        default="config.example.toml",
        help="Path to a TOML config file.",
    )
    return parser.parse_args()


async def async_main() -> int:
    args = parse_args()
    config = load_config(args.config)

    data_provider = build_market_data_provider(config.data, config.chainlink)
    market_client = build_prediction_market_client(config.prediction_market)
    detector = ExampleMomentumDetector(
        lookback_ms=config.research.lookback_ms,
        min_move_bps=config.research.example_min_move_bps,
    )
    recorder = JsonlRecorder(config.research.output_path)
    runner = MomentumResearchRunner(
        data_provider=data_provider,
        market_client=market_client,
        detector=detector,
        recorder=recorder,
        market=config.prediction_market.market,
        post_signal_horizons_ms=config.research.post_signal_horizons_ms,
    )

    count = await runner.run()
    print(f"Recorded {count} synthetic signal-effect events.")
    print(f"Output: {config.research.output_path}")
    return 0


def main() -> None:
    raise SystemExit(asyncio.run(async_main()))


if __name__ == "__main__":
    main()

