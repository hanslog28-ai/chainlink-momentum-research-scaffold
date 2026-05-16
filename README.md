# Chainlink Data Streams Momentum Research Scaffold

This repository is a public-safe scaffold for a short-horizon crypto momentum
research project. It is intended to show the research structure, data
requirements, and where Chainlink Data Streams would fit into the pipeline.

The private production strategy, proprietary thresholds, order routing logic,
market making logic, wallet configuration, and venue-specific execution code
are intentionally not included.

## Research Goal

The project studies whether low-latency BTC/USD price movement can be used to
measure short-term price discovery in binary prediction markets.

At a high level, each research sample aligns:

- A BTC/USD reference price tick.
- A normalized momentum signal.
- A prediction market order book snapshot before the signal.
- Prediction market order book snapshots after the signal.
- A direction and delay analysis result.

The goal is not to publish a live trading system. The goal is to build a clean
event-study framework for measuring whether a signal leads, lags, or simply
confirms movement that is already visible in the prediction market.

## Why Chainlink Data Streams

Chainlink Data Streams are a natural fit for this research because the project
needs:

- Low-latency BTC/USD reference data.
- Reliable timestamps for event alignment.
- A data source that can be evaluated separately from exchange WebSocket noise.
- A production-grade data path that can later replace the mock provider in this
  scaffold.

This scaffold includes a `ChainlinkDataStreamsClient` placeholder. The concrete
implementation should be wired to the official Chainlink Data Streams
integration path after access is approved.

## What Is Included

- A provider interface for market data.
- A mock BTC/USD stream for local demos.
- A placeholder Chainlink Data Streams client.
- A generic momentum detector.
- A prediction market snapshot interface.
- A JSONL event recorder.
- A research runner that aligns signal time, reference price, and post-signal
  market snapshots.

## What Is Not Included

- Real wallet or API keys.
- Real order submission.
- Proprietary thresholds.
- Proprietary risk controls.
- Venue-specific execution logic.
- Historical private datasets.
- Production latency optimizations.

## Repository Layout

```text
chainlink-momentum-research-scaffold/
  config.example.toml
  pyproject.toml
  src/momentum_scaffold/
    __main__.py
    config.py
    data_streams.py
    models.py
    prediction_market.py
    recorder.py
    research.py
    signals.py
  docs/
    architecture.md
    data_contract.md
  tests/
    test_signal_engine.py
```

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m momentum_scaffold --config config.example.toml
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m momentum_scaffold --config config.example.toml
```

The demo writes JSONL research events to `runs/demo_signal_effects.jsonl`.

## Example Output

Each signal effect record is designed to answer four research questions:

1. Did the prediction market move in the same direction as the reference signal?
2. How long after the reference signal did the prediction market begin moving?
3. How long did the main price adjustment take?
4. How does signal strength relate to direction accuracy and move magnitude?

The demo output is synthetic. It exists only to show the data shape.

## Chainlink Integration Point

The integration boundary is:

```python
from momentum_scaffold.data_streams import ChainlinkDataStreamsClient
```

Replace the placeholder methods in `ChainlinkDataStreamsClient` with the
approved Chainlink Data Streams client flow, then keep the rest of the research
pipeline unchanged.

## Safety Note

This repository is a research scaffold. It does not place trades and does not
contain execution logic.

