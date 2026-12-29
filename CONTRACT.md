# Data contract v1 · Development sample

P1 reads the audited source panel and builds one local package. Each downstream project verifies the manifest before reading the same package. Use the supplied eligibility rules, trading calendar and returns throughout.

Returns use decimal units unless marked in basis points (bp). Dates refer to the New York session close. Close-based observations are unavailable for intraday decisions.

## P1 outputs

| File | Fields and conventions |
|---|---|
| `features.parquet` | One row per `date, ticker` with F01–F40, F91–F95, SD21 and `available_at`. SD21 is the sample standard deviation of 21 consecutive simple daily returns through formation. Apply eligibility at formation and preserve missing scores. |
| `labels.parquet` | Keyed by `date, ticker, horizon`. Fields are `entry`, `exit`, `label_available_at` and `forward_return`. Keep labels out of predictors. A training target needs an observed exit price and a completed holding period. |
| `manifest.json` | Version, provenance, date range, universe and eligibility, factor and control lists, checksums, row counts and missingness. Record unknown causes as unknown. |

### Timing

- The first package covers development only. Form at month-end and enter at the next trading close. Horizon `M` exits at the first close after the following month-end. Fixed horizons count 1, 2, 5, 10, 20, 40 or 60 trading sessions after entry. Simple return equals exit price divided by entry price minus one. Never shorten a horizon at a boundary. Preserve missing targets or count omitted rows separately.
- At training time, join only mature labels. The monthly label from the previous formation usually remains unavailable at the current month-end. P3 uses average cross-sectional ranks of valid future returns to define five classes for training and scoring. Keep P4’s cross-sectionally demeaned return targets separate from P3’s class probabilities.
- Close-time availability is a research assumption. Results remain exploratory pending permanent security identifiers, point-in-time membership and authorized evidence on adjustments and delistings. Version and universe are table-level constants. A future long table will use `date, ticker, factor_id, version`.

## Cross-project interfaces

| Flow | Required fields | Units and checks |
|---|---|---|
| P3 → P4 | Decision key, training cutoff, model version, class definitions, five probabilities and comparator | Out-of-sample probabilities sum to 1 per key. Calibrate expected returns on mature labels only. |
| P4 → P5/P6 | Security, forecast origin and availability, entry, exit, horizon, forecast, units, error estimate, model version, training cutoff and label maturity | Use monthly forecasts for monthly diagnostics only. Multi-horizon work requires expected log returns with a common origin. Taking the log of expected gross return changes the estimand. |
| P2 → P5 | UTC event time, exchange session, sequence, side, size, quote age, latency, estimated one-way cost and availability | Quote costs in bp of traded notional. Store realized costs separately. Estimates remain simulated pending event-level calibration. |
| P5 → P6 | `synthetic.py` exposes `make_paths(seed=42, n=256)` returning `truth, H, observed, cov` | NumPy shapes are `(n,20)`, `(3,20)`, `(n,3)` and `(3,3)`. Cumulative expected log returns cover 1, 5 and 20 days in decimals. Observations equal `truth @ H.T` plus noise. Reserve truth for scoring or independent training. |

P2 and P5 simulations run on separate clocks. P6 imports the P5 path generator directly. Keep synthetic signals separate from historical features. Apply the [study protocol](PROTOCOL.md) at each handoff.
