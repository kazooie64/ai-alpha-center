![Greek alpha beside Kookmin Bank’s daily closing prices in Korean won and same-day share volume, March 31 to April 29, 2008.](alpha-instrument.svg)

# AI Alpha Center

AI Alpha Center introduces Alpha Engine, a private research tool for stocks and crypto. The engine, market data, and validation tests remain private.

[**See the public offline example ↓**](#offline-example)

<details>
<summary>How to read the price line and volume bars</summary>

Each point is Kookmin Bank’s daily close. The bar directly below it counts shares traded that day: taller means more shares, green means the close rose, and red means it fell versus the previous session. Gray marks the first session, with no prior close shown. This is a historical example, separate from the fictional Python demo and not an Alpha Engine result. [Source: Kookmin Bank’s SEC filing, p. 13](https://www.sec.gov/Archives/edgar/data/1143680/000119312508096932/d425.htm).

</details>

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
