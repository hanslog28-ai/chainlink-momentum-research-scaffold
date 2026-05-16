# Architecture

This scaffold is intentionally small. It separates data ingestion, signal
detection, market snapshot collection, and event recording.

```text
Reference Data Provider
  -> Momentum Detector
    -> Prediction Market Snapshot Provider
      -> Signal Effect Recorder
```

## Components

### Reference Data Provider

`MarketDataProvider` emits normalized BTC/USD price ticks.

The demo uses `MockPriceStream`. A production research build should replace it
with `ChainlinkDataStreamsClient` after access is approved.

### Momentum Detector

`ExampleMomentumDetector` computes an illustrative short-horizon move in basis
points. It is deliberately generic and is not the private production signal.

### Prediction Market Snapshot Provider

`PredictionMarketClient` returns a normalized binary market snapshot:

- UP bid and ask.
- DOWN bid and ask.
- Capture timestamp.

The mock client is deterministic and only exists to demonstrate the event-study
data shape.

### Signal Effect Recorder

`JsonlRecorder` writes one line per event. JSONL is used because it is easy to
stream, append, compress, and analyze with Python, DuckDB, or external models.

## Latency Research Boundary

This public scaffold does not implement production latency optimizations. A
private build can add:

- Authenticated Chainlink Data Streams retrieval.
- Local monotonic timestamping.
- Independent network timing traces.
- Prediction market WebSocket book state.
- Venue-specific order book normalization.

