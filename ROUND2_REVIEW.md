# Round two · Research decisions

**2026-12-30 · Keep F15 as a documented control. Pause promotion and further tuning on this panel.** The monthly experiments did not establish incremental prediction of return classes, short losses or average returns. The direction of a small trading difference changed with the position-sizing rule. These experiments reuse one development history. They do not provide independent replications.

[Shared protocol](ROUND2_PROTOCOL.md) · [Input contract](CONTRACT.md) · [First review](REVIEW.md)

## Three different targets

The selected FRE 7241 panel covers 238 development formation months from 1990 through 2009. Each January refit uses only mature outcomes. The monthly evaluation covers January 2000 through October 2009. All three studies forecast 77,037 stock-months and score 77,029 observed returns. Eight missing outcomes remain in the forecast universe. The unit for inference is the month. The 95% intervals use six-month blocks.

| Question | Increment from including F15 | 95% interval | Decision |
|---|---:|---:|---|
| [P1 excess loss above a 10% stock gain](ROUND2.md), direct regression | −0.698 | [−2.528, 0.910] | No evidence of lower squared error |
| [P3 monthly return quintile](https://github.com/mengmeng12/information-theoretic-alpha/blob/main/ROUND2.md), tree classifier | 0.00006245 | [−0.00014493, 0.00027814] | Reproduced the original log loss result |
| [P4 demeaned return forecast](https://github.com/mengmeng12/dynamic-alpha-combination/blob/main/ROUND2.md), Ridge | −0.656 | [−1.633, 0.531] | Retain the ablation as a control |

Positive means lower loss with F15. P1 and P4 report millionths of squared decimal return. P3 reports nats. P1 and P3 condition on 44 other factors plus SD21. P4 uses the 44 other factors alone and predicts returns relative to the cohort mean. The class probabilities in P3 are neither portfolio weights nor estimates of dollar losses. P1 averages historical excess losses within each class over training observations. P4 estimates class returns with equal weight per mature month. The P3 reviewer challenged the interpretation of the joint ablation. Follow-up checks switched F15 separately in each branch of the tree blend. All four intervals included zero. Different controls and model classes still prevent attributing the difference to nonlinearity alone.

## Three challenges to the initial intuition

1. **Does copying a signal create information?** For an exact copy of X, the additional conditional information of the copy about Y given X is zero. Ridge can still change its predictions. Splitting a coefficient equally between two identical columns halves its squared penalty. On the historical panel, copying F15 changed predictions by up to 0.000577 in decimal return. Scaling both copies by 1/√2 reduced the difference to 4.34 × 10⁻¹⁷. P3 independently checked SD21. A model can use a representation differently without acquiring another observation.
2. **Should weak standalone signals be discarded?** [P4's 100-seed experiment](https://github.com/mengmeng12/dynamic-alpha-combination/blob/main/EXTENSIONS.md) holds population signal strength fixed. Screening by ICIR helped in the sparse independent corner and hurt in the dense primary design. At 80% active predictors and .8 within-family correlation, screening raised Ridge MSE by 0.002533 [0.001410, 0.003655]. That finding does not identify F15 as useful. On 100 common historical months, including F15 changed the average spread after a 10 bp one-way fee by +2.41 bp at fixed leg sizes and −2.00 bp with matched trailing risk estimates.
3. **Does positive coalition credit justify keeping a factor?** P4 evaluated all 32 coalitions of five families at a fixed Ridge penalty. The risk family earned +5.19 millionths in average marginal contribution (Shapley), yet removing it from the full model reduced loss by 1.75 millionths. Its contribution depends on the other families present. The liquidity family earned +24.08 of the total +27.71 millionths, and removing it raised error by 16.70 millionths. These figures allocate prediction gains under a specified model. They cannot identify crowding, causal effects, or any single family member's economic contribution.

## Forecast horizon and execution

[P2 remains on standby](https://github.com/mengmeng12/microstructure-alpha/blob/main/RESULTS.md). Reopen when permitted time-ordered trades and quotes, session coverage and timestamp semantics can be verified. One-way fees in these studies are sensitivity scenarios.

[P5 response profiles and cost optimization](https://github.com/mengmeng12/alpha-decay-modeling/blob/main/ROUND2.md) cover six historical factors across seven nonoverlapping horizon segments. None met the rule for fitting a single positive monotone decay. F15 had positive mean Rank IC through day 20 and negative top-minus-bottom spreads in every segment. A rank statistic weighs the entire ordering and discards magnitudes. A spread depends on two selected tails and their magnitudes. The discrepancy is consistent with several mechanisms. It does not by itself isolate the short leg.

In 2,048 independent simulated episodes with unit state noise and a 10 bp fee, shrinkage reduced average net payoff from 15.35 to 6.98 bp. Lower risk penalties lifted utility by 8.21 bp [2.86, 13.56] relative to the raw estimate, yet the difference against a fixed position using the same posterior was −0.15 bp [−1.07, 0.76]. A utility improvement can coexist with a lower payoff.

[P6 strategy comparison](https://github.com/mengmeng12/alpha-deconvolution/blob/main/ROUND2.md) uses P5's fee-aware solver and evaluator on 2,048 independent 20-session episodes with separate forecast-error and realization streams. At 10 bp one way, generalized Ridge reduced segment MSE from 357.52 to 255.01 bp² versus differencing. Mean net payoff fell from 12.55 to 7.88 bp. The paired difference was −4.67 bp [−7.50, −1.85]. The nonannualized Sharpe difference of +0.00684 [−0.00021, 0.01389] was inconclusive. Holding for 20 days achieved 12.35 bp and a Sharpe of 0.09169, versus 0.09097 for Ridge. Doubling assumed noise SD reversed the MSE ranking. Keep the simple benchmarks. The simulation used common risk preferences but different realized exposures and no leverage cap. Its independent episodes do not establish historical strategy returns.

## Decision and next comparison

Prioritize a **liquidity redundancy test** when the historical universe can be checked. Removing F91 (Amihud illiquidity) increased development MSE by 16.05 millionths [6.78, 28.92] after retuning Ridge. This exploratory result came from the same panel used to select the question. Check the factor definition, inputs, tradability and possible overlap with traded value first. Freeze a control using lagged traded value and volatility, compare adding F91 on identical eligible dates, and match forecast risk and turnover budgets before evaluating net spreads. Stop if the incremental error reduction vanishes after the controls or the net improvement disappears under plausible trading costs. Specify thresholds, multiplicity and time boundaries before scoring. No further sample has been opened.

P4 currently supplies demeaned monthly simple-return forecasts. Historical P6 needs cumulative expected log returns for 1, 5 and 20 sessions from the same origin, plus training-only forecast error estimates. The monthly output cannot fill that gap. Historical membership, corporate actions, delistings, borrow availability and execution costs remain unverified. The 2010–2017 review sample stayed closed, 2018–2025 stayed sealed and 2026 was excluded from tuning.
