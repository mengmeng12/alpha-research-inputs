# First-round study protocol · 2026-12-29

Each project addresses three questions separately. Which information survives a change in representation? How much predictive value can a fixed model extract? How much of that value remains after other traders respond, prices move and orders reach the market?

## Scope and controls

- Use 1989 only for warm-up. Split the 1990–2009 development period chronologically. The team has seen 2010–2017. Reserve it for review after freezing definitions, hyperparameters, selection rules and stopping criteria. Keep 2018–2025 sealed and exclude 2026 from tuning. Round one permits development data and independent simulations only.
- P1 alone converts source files into shared research inputs. Each release records version, provenance, keys and coverage checks. Course tickers apply only to this data version. Historical constituents, adjustments, delistings and tradability remain unverified. Recheck identifiers, availability dates and permissions for each vendor replication.
- Expand training windows by complete cross-sections. Features must be available at the decision time and training labels must mature before fitting. Leave targets missing across boundaries. Fit imputation, scaling, screening and tuning exclusively on training data. Score models on identical rows. Retain extreme future returns and distinguish missing prices from zero returns.
- Specify one primary comparison, evaluation units, cost assumptions, seed and failure criteria before each run. Record every attempt and negative result. Use development evidence to design the next test. Before formal comparisons, specify the minimum useful gain, test family and multiplicity adjustment. Aggregate paired differences by date and account for serial dependence. Stock rows do not count as independent time periods.
- For long–short tests, report returns per unit of long notional. Target one unit per leg, charge opening and liquidation trades and rebalance from drifted holdings. Report one-way costs of 0, 5, 10 and 20 bp separately. One bp equals 0.0001. Synthetic single-asset studies may specify their own units and boundary positions. Assumed fees do not establish executable prices.
- Publish methods, code, synthetic examples and reviewed aggregates only. Keep source data, security-level values, model artifacts, credentials, machine paths and run directories local. Readers can reproduce synthetic studies without the private course panel.

## Cross-project review

| Handoff | Check | Action if the check fails |
|---|---|---|
| P1 → P3/P4/P5 | Version, key uniqueness, availability, units, matched cross-sections, boundaries and missingness | Pause historical experiments |
| P3 ↔ P4 | Compare feature ablation and duplicate columns on the same target to isolate penalty effects | Withhold claims of unique information |
| P2 ↔ P5 | Separate pre-event prices, observable signal prices, arrival quotes and executable prices | Withhold attribution to trading speed |
| P5 ↔ P6 | Align origins and horizons, separate truth, observations and estimates, then check reaggregation | Report only identifiable segments |
| All projects → director | Data version, frequency, commands, baselines, negative findings, limitations and next falsification test | Defer review-period evaluation |

## First-run specifications

Registered on 2026-12-29 for development and synthetic checks. Random experiments default to seed 42. Each results page records its configuration. These tests support no conclusions about live performance.

| Project | First deliverable | Decision rule |
|---|---|---|
| P1 | Monthly V2 features and separate labels | Verify 238 formation months, unique keys, chronological order and monthly agreement with the V2 archive |
| P3 | Start with 1990–1999 and refit each January in 2000–2009. Compare multinomial logistic regression and shallow boosted trees with and without F15, controlling for 44 other factors and SD21. | Use paired monthly log loss differences and a 95% interval with six-month blocks. The tree comparison is primary. Pause if its lower bound is at or below zero. Calibration and model contrasts are secondary. |
| P4 | Compare Ridge and Lasso under sparse signals, dense signals and pure noise. Test penalty invariance under duplication. | Measure MSE relative to zero forecasts and report screening costs. A historical F15 ablation remains a separate test. |
| P5 | Simulate fast and slow AR(1) paths with identical starting positions and compare known and misspecified decay | Report paired utility gaps, turnover and costs. Treat intervals spanning zero as inconclusive. |
| P2 | Test causal quote matching and latency on synthetic events | Changing future quotes must leave past signals unchanged. Reject ambiguous orderings and separate signal prices from execution prices. |
| P6 | Reuse P5’s cumulative expectations and noise interface | Recover noiseless segment sums. Report segment error and reaggregation bias under noise. Reject daily identification if changing priors reverses trades. |
