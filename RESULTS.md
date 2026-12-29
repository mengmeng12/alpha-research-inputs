# P1 · Development data validation

**2026-12-29 · The local package passed the delivery checks.** These checks establish input consistency. F15’s value in a portfolio remains open.

The selected FRE 7241 equity sample uses 1989 for warm-up. The 238 month-end formation dates run from January 1990 through October 2009. Exits must occur by the end of 2009. All horizons use the V2 calendar, which omits the final two formation months even for shorter horizons.

| Check | Development result |
|---|---|
| Features | 127,148 rows with unique `date, ticker` keys, 45 V2 scores and SD21 |
| Labels | 1,017,184 rows across 8 horizons. Each horizon matches the feature keys. |
| Monthly reconciliation | Entry and exit dates, eligible counts and F15 pair counts matched the archived figures in all 238 months. Maximum absolute rank IC difference below 2 × 10⁻¹⁶. |
| Missing observations | 8 monthly rows lacked prices, 725 targets at 60 days crossed the cutoff and 1,225 rows lacked SD21. All remain missing. |
| Tests | 4 synthetic tests passed, covering dates, missing prices, split boundaries, feature timing, duplicate keys and premature label availability. |

## Reproduce the checks

Use Python 3.11 or later with NumPy, pandas and PyArrow. The synthetic tests run independently. Building requires authorized access to the V2 archive and a fresh output directory. Set the environment variables to private local paths. To verify an existing package, run only the final command.

```sh
python -B -m unittest -v test_inputs
python -B inputs.py --source "$V2_SOURCE" --out "$DEV_PACKAGE"
python -B inputs.py --verify --out "$DEV_PACKAGE"
```

Before import, the builder checks the audit manifest, the 2017 export boundary and SHA-256 checksums for three input files. It filters prices through December 2009, loads only development scores and uses the development F15 rows from the monthly summary for reconciliation.

SD21 uses the V2 F15 full-window validity mask. For each valid window, the builder verifies the negative maximum daily return against the stored score and calculates the 21-day sample standard deviation. Labels use simple close-to-close returns. A missing price leaves the return missing. The builder rereads the package to verify checksums, row counts, keys and timestamps. See the [data contract](CONTRACT.md).

## Limits

Historical membership, adjustments, delistings and actual availability times still need independent verification. Course tickers are version-specific. This check reused the other 44 scores and did not test execution costs or review-period performance. P3 and P4 must hold evaluation rows fixed when dropping sparse features and train only on labels available before fitting.
