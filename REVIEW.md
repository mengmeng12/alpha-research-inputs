# First cross-project review · 2026-12-29

**F15 stays in development.** The historical test did not establish a stable improvement in return classification. Retain the original negative findings. The synthetic studies tested methods and interfaces without selecting a trading strategy. All 27 synthetic tests passed.

## Does a different representation add predictive value?

P1 fixes the data version, time boundaries and missing-value rules. P3 adds and removes F15 against a fixed control set. P4 checks whether duplicating a variable changes predictions through regularization alone. These tests address comparability, predictive gain and attribution in turn. A deterministic transformation cannot increase the mutual information between the full input and the target, but it can change how much a particular model learns.

- [P1 validation](RESULTS.md) reconciled all 238 formation months with the original study. SD21 and F15 share the same window and availability mask. P3 used only this package.
- [P3 distribution forecasts](https://github.com/mengmeng12/information-theoretic-alpha/blob/main/RESULTS.md) covered January 2000 through October 2009. With the other 44 factors and SD21 held fixed, the 95% interval for the tree model’s gain was [−0.00014493, 0.00027814] nats. Logistic regression also showed no stable improvement. Five return classes cannot measure the size of a tail loss.
- [P4 simulations](https://github.com/mengmeng12/dynamic-alpha-combination/blob/main/RESULTS.md) confirmed that duplication can change the penalty. For a future P3 diagnostic, standardize SD21 first, then replace it with two copies divided by √2. Fix the logistic regression penalty and set a numerical tolerance in advance. For trees, add an unscaled duplicate. If the duplicate produces a gain comparable to F15’s, suspend attribution to new information. P3 has yet to run this diagnostic.

## When can a trader capture the value of information?

- [P2 synthetic events](https://github.com/mengmeng12/microstructure-alpha/blob/main/RESULTS.md) separate the event, signal visibility, arrival and exit. The paths illustrate both early repricing and late execution. The simulation specifies the other trader’s response time, leaving real market behavior unidentified.
- [P5 holding policies](https://github.com/mengmeng12/alpha-decay-modeling/blob/main/RESULTS.md) stress-tested positions optimized at zero proportional fees. At 10 bp one way, a fixed position led by 6.84 bp of utility. Include proportional fees in the optimization before assessing whether this advantage persists.
- [P6 segment recovery](https://github.com/mengmeng12/alpha-deconvolution/blob/main/RESULTS.md) imported the P5 generator. Three cumulative values leave the directions of individual daily trades undetermined. A fixed prior reduced error in the simulation. At 10 bp one way, cash still outperformed both methods.

P2, P5 and P6 use one-way basis points. P2’s transaction quotes already include the spread. Recalibrate event-level costs before applying them at daily frequency. P5 uses daily holdings, full covariance, simulated realized returns, impact and carrying costs. P6 uses capped segment positions, independent daily risk and conditional means. The utility levels are not directly comparable. The next comparison needs shared paths, position limits and a common scoring function.

## Next research questions

Report Shapley allocations and the loss from dropping a factor from the full model alongside standalone rank IC, distributional gains and net utility. Shapley values allocate shared contributions. Removing a factor tests whether the remaining set can replace it. Validate attribution on synthetic redundancy and synergy examples before applying it to equities. Strategic behavior, crowding and price discovery still require event-level evidence.

The first round did not use 2010–2017 for review or access the sealed holdout. Historical constituents, adjustments, delistings and time coverage remain unverified. Retain the current split until additional time periods become available.
