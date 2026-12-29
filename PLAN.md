# P1 · Shared research inputs

## Research question

How much predictive information can a model extract from different summaries of the same price history, such as its maximum return, volatility or rank? The first round prepares development inputs. We retain all 45 monthly V2 factors and their failure records. SD21 provides a control over the same window as F15 without changing the original family of tests.

## Deliverables

Use 1989 only for warm-up. Release a local development package covering 1990–2009. At each month-end close, build one row per `date, ticker` with F01–F40, F91–F95 and SD21. F15 is the negative of the largest simple daily return in the last 21 trading sessions. SD21 is the sample standard deviation over those sessions. Record the version, coverage, availability and missingness.

Keep labels in a separate table. Enter at the next close. Exit the monthly position at the first close after the following month-end. Also calculate cumulative simple returns for 1, 2, 5, 10, 20, 40 and 60 trading days after entry. Record entry, exit and label availability for each horizon. Leave targets missing when they cross the boundary. Select positions using only information available at formation.

## Evaluation and stopping rules

P3 adds and removes F15 while holding the other 44 factors and SD21 fixed. Compare five-class log loss on identical stocks and months. P4 uses duplicate columns to test the effect of regularization. Report rank IC, quintile returns, short-leg tail exposure and returns after costs separately. P5 examines holding periods. P6 distinguishes realized returns from forecasts. P2 needs transaction-level evidence to calibrate costs beyond the daily proxies F91–F95.

Block delivery on duplicate keys, timing mismatches, ambiguous units or look-ahead bias. Tickers identify securities only within this data version. Results remain exploratory until membership, adjustments and delistings are verified. Suspend claims of incremental value if the block interval fails to support a positive gain. See the [study protocol](PROTOCOL.md).
