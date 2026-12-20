# Project scope - MarketPulse The Lebanese

Status: pending instructor approval - version of 2026-12-20

## 1. Team

| Member | GitHub | Role |
| --- | --- | --- |
| Hugo Clauzon (lead) | @HugoYahh | Foundations, CI, integration |
| Rudy | @rudyyj | Data |
| Mathis | @Mathis2103 | Analytics |
| Enrique | @Enrique-JaraRon | Dashboard |

Repository: https://github.com/HugoYahh/marketpulse-thelebanese

## 2. Financial question

Over the last 12 months, did an energy stock (TotalEnergies) and a luxury
stock (LVMH) outperform or underperform the CAC 40, and with what risk?
Target audience: a retail investor comparing two very different sectors of
the French market against their common benchmark.

## 3. Universe

| Role | Name | Yahoo ticker | Bloomberg identifier | Exchange | Currency | Link to the index |
| --- | --- | --- | --- | --- | --- | --- |
| Benchmark | CAC 40 | ^FCHI | CAC Index | Euronext Paris | EUR | benchmark |
| Instrument A | TotalEnergies SE | TTE.PA | TTE FP Equity | Euronext Paris | EUR | CAC 40 constituent |
| Instrument B | LVMH | MC.PA | MC FP Equity | Euronext Paris | EUR | CAC 40 constituent |

Same exchange and same currency: no FX conversion, same trading calendar.

## 4. Data

- Source: Yahoo Finance through yfinance. Offline sample dataset in
  `data/sample/` for tests and as a fallback, always labelled SAMPLE.
- Bloomberg: provider written in APPROVED_SAMPLE mode, no LIVE connection.
- Period: rolling 1 year. Frequency: daily.
- Field: adjusted close (dividends and splits), to compare total
  performance rather than raw prices.
- Non-trading days and missing dates: only dates common to the 3 series are
  kept (no interpolation). Dropped dates are counted and displayed.
