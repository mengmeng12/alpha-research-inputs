# P1 · Predicting the size of a short's right-tail loss

## Internal protocol recorded before scoring · 2026-12-30

Does F15 improve the conditional mean forecast for the part of a monthly short loss beyond ten cents per dollar short? Use the fixed round stress threshold 10% for a monthly holding. The target is Y = max(R − 0.10, 0) for each stock's M simple return. A 17% rise gives Y = 0.07 and a 6% rise gives zero. This deliberately includes zero observations. It measures expected excess over a fixed threshold, distinct from expected shortfall conditional on breaching it. No alternative thresholds, exclusions of extreme outcomes or tuning.

1. Read only the verified local dev_v1 and p3_v1 packages. Use the selected FRE 7241 development panel, starting January 1990. Refit each January from 2000 through 2009 on complete monthly cohorts whose scheduled label date precedes January 1. Forecast every decision in the year, excluding missing outcomes only from scoring and fitting. Use identical stock-months for all models.
2. The primary pair uses squared-error HistGradientBoostingRegressor fitted directly to Y. Compare 44 V2 controls plus SD21 against these same features plus F15. Impute with training column medians, falling back to zero. Use equal training row weights, depth 2, 20 iterations, learning rate 0.1, minimum leaf size 100, no early stopping, seed 42, one thread. Floor predictions at zero. Compare both with the expanding training mean of Y and a zero forecast.
3. Primary statistic is MSE without F15 minus MSE with it. Average squared errors within each month and then across months. Estimate the 95% percentile interval using 10,000 resamples of consecutive six-month blocks drawn with replacement and trimmed to 118 months, seed 42. Pause this use if the lower bound is nonpositive or if the augmented model fails to beat the historical mean. Report monthly wins, MAE and mean predictions as diagnostics.
4. Separately, map each of P3's four probability vectors to an amount using the five within-class training means of Y. Construct classes as in P3 using average monthly percentile ranks multiplied by five and rounded up. Hold the mapping fixed throughout each evaluation year. This tests a coarse approximation that ignores feature-dependent variation within classes. The direct regression uses no P3 predictions. The mapped comparisons cannot override the primary test.
5. This is a prediction study over all eligible stocks. A zero amount prediction only benchmarks statistical loss. Taking no position creates zero short exposure. There are no simulated holdings, fees, turnover or trading gains.

## Development result · 2026-12-30

**Pause F15 for this use.** Direct regression beat the historical mean on MSE, but adding F15 slightly increased the error. The paired interval includes zero. In a follow-up count of exact monthly MSE ties with the models unchanged, 82 months tied, 16 improved and 20 deteriorated. The counts offer little evidence that F15 changed the monthly scores consistently. They do not identify whether any individual tree split on F15.

The verified deliveries matched 77,037 decisions per arm from January 2000 through October 2009. Eight lacked realized prices. Of the 77,029 scored decisions, 13,309 had positive excess. The equally weighted mean of monthly average realized Y was 0.019364 per dollar short. All forecasts below use the same sample. MSE is measured in squared decimal returns. MAE and the forecast means are amounts per dollar of short notional.

| Forecast | F15 | MSE | MAE | Mean forecast |
|---|---|---:|---:|---:|
| Zero amount | — | 0.006764948 | 0.019364 | 0 |
| Expanding mean | — | 0.006419210 | 0.031129 | 0.017016 |
| Direct regression | No | 0.005729222 | 0.030128 | 0.019830 |
| Direct regression | Yes | 0.005729920 | 0.030129 | 0.019832 |
| P3 trees mapped to amounts | No | 0.006257054 | 0.030159 | 0.016828 |
| P3 trees mapped to amounts | Yes | 0.006258317 | 0.030161 | 0.016821 |
| P3 logit mapped to amounts | No | 0.006168164 | 0.029414 | 0.016094 |
| P3 logit mapped to amounts | Yes | 0.006169086 | 0.029413 | 0.016083 |

| Paired gain from F15 | MSE reduction × 10⁶ | 95% block interval × 10⁶ | Months improved |
|---|---:|---:|---:|
| Direct regression, primary | −0.698 | [−2.528, 0.910] | 16/118 |
| Mapped trees | −1.264 | [−3.290, 0.365] | 48/118 |
| Mapped logit | −0.921 | [−4.048, 0.792] | 57/118 |

The zero forecast had the lowest MAE. Most outcomes are zero, and absolute error targets a median. Squared error targets a conditional mean, the quantity needed to estimate average excess loss. The P3 mapping approximates that mean with a probability-weighted sum of historical class averages. Two stocks in the highest return quintile can have very different losses. The comparison combines different objectives, estimators and representations, so it cannot isolate the cost of grouping alone.

## How to evaluate a factor beyond this test

| Question | Evidence and next check |
|---|---|
| Standalone ranking | Retain the V2 monthly result and original cost screen. Examine both legs, quintile ordering and tail contributions separately. |
| Partial ranking | Keep the original F10 comparison. A positive partial rank IC against one control cannot establish value over the other 44 and SD21. |
| Predictive information | P3 tests five-class log loss. P1 tests loss magnitude. Neither comparison establishes the population conditional mutual information. |
| Coalitions | For a fixed target, average the marginal reduction in out-of-sample loss over prespecified feature-group entry orders. Compare with duplicate-feature controls for regularization effects. |
| Deletion | Refit with and without the factor on identical rows. Here each mapped arm also drops F15 upstream. A full-pipeline ablation must remove any additional derived F15 inputs downstream. |
| Net returns | Before proposing a short exposure limit, compare identical risk and turnover budgets against no trade. Include opening, drift, liquidation, borrow and impact. No such portfolio test was performed here. |

The fixed monthly threshold differs from the earlier daily attribution threshold. The sample covers all eligible names rather than the tradability of a particular short basket. Reported intervals describe this dependent development sequence and do not incorporate a search across research questions. Historical constituents, price adjustments, delistings and practical availability remain unverified. No review or holdout period was used. A new claim would require independently verified data, a frozen target and a positive lower bound for incremental performance.

## Reproduction

The [input verifier](inputs.py) checks dev_v1 first. The sibling P3 loader checks p3_v1 and its link to the same source manifest. Public synthetic tests need NumPy, pandas, scikit-learn (tested with 1.6.1) and threadpoolctl. The development run additionally requires PyArrow and both authorized local deliveries. The script prints aggregate diagnostics only.

```sh
python -B -m unittest -v test_tail_amount
python -B tail_amount.py
```

Five synthetic tests passed, covering the excess target, maturity boundary, class amounts, key alignment, duplicate rejection and block resampling.
