# Data Contract

The research pipeline writes JSONL records. The demo emits synthetic records
with this shape:

```json
{
  "type": "signal_effect",
  "signal_id": "sig-000001",
  "symbol": "BTC/USD",
  "direction": "UP",
  "signal_ts_us": 1770000000000000,
  "reference_price": 65000.12,
  "momentum_bps": 5.4,
  "pre_snapshot": {
    "ts_us": 1770000000000000,
    "up_bid": 0.49,
    "up_ask": 0.50,
    "down_bid": 0.50,
    "down_ask": 0.51
  },
  "post_snapshots": [
    {
      "horizon_ms": 100,
      "snapshot": {
        "ts_us": 1770000000100000,
        "up_bid": 0.50,
        "up_ask": 0.51,
        "down_bid": 0.49,
        "down_ask": 0.50
      }
    }
  ],
  "direction_correct": true,
  "move_start_delay_ms": 100,
  "max_directional_move_ticks": 1
}
```

## Core Research Questions

Each event should support four questions:

1. Did the prediction market move in the signal direction?
2. How long did it take for the prediction market to begin moving?
3. How long did the main adjustment take?
4. How does reference signal strength relate to market movement magnitude?

## Public Safety

This data contract avoids private production details:

- No wallet fields.
- No order identifiers.
- No proprietary routing decisions.
- No private threshold formulas.
- No venue-specific execution payloads.

