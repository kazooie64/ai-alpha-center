![Greek alpha beside an illustrative dollar price chart and interval volume bars.](alpha-instrument.svg)

# AI Alpha Center

AI Alpha Center introduces Alpha Engine, a private research tool for stocks and crypto. The engine, market data, and validation tests remain private.

[**See the public offline example ↓**](#offline-example)

*Illustrative chart: bar height shows simulated volume per interval. Green means price ended above the interval’s opening price; red means below; gray means unchanged.*

The example is standalone arithmetic on fictional prices, not Alpha Engine output. Alpha scores are research rankings, not forecasts; cost-aware backtests include modeled trading costs. Neither is a live-trading result or a promise of future performance.

## Offline example

This standard-library-only example turns the synthetic prices `100 → 105 → 98 → 101` into successive percentage changes. Run [example.py](example.py) from the repository root with Python 3.6 or later; it needs no packages or network access.

```bash
python example.py
```
```text
Simple returns using synthetic prices:
100 -> 105: +5.00%
105 ->  98: -6.67%
 98 -> 101: +3.06%
```

All rights reserved. See [LICENSE](LICENSE).
