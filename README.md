# AI Alpha Center

AI Alpha Center is the public home for Alpha Engine, a private research tool for stocks and crypto. It lets users inspect a ticker's score and review a backtest that accounts for trading costs. The engine code, research data, and validation tests remain private.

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
