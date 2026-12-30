# Round two · Review rules and interfaces

**2026-12-30.** The first [protocol](PROTOCOL.md) and [input contract](CONTRACT.md) remain in force. This round uses only local dev_v1 inputs through 2009 and separately labeled synthetic experiments. Each study specifies its comparison before scoring. These are internal development protocols without external preregistration. The results cannot qualify a live strategy.

## Scope

- P1 tests a new target, the size of right-tail losses on a short. Retain the original F15 forecast, cost and probability results.
- P2 remains on standby until ordered trades and NBBO quotes, permissions, units and coverage can be verified. Fees of 0, 5, 10 and 20 bp one way are scenarios.
- P3 reproduces the four probability models and checks feature duplication. P1 and P4 read the same verified local probabilities. None are trading weights.
- P4 starts with historical baselines, ablations, family attribution and execution diagnostics. After these checks, run the controlled experiment in [the extension plan](https://github.com/mengmeng12/dynamic-alpha-combination/blob/main/EXTENSIONS.md).
- P5 separates historical score decay from simulated decisions under noisy forecasts. P6 compares segment estimates and trading rules with P5, including covariance misspecification. Apply one evaluator to compare policies.
- Any reviewer may challenge the proposed design. Preserve the existing baseline, compare evidence on matched samples and state what observation would change the decision.

## Acceptance checks

Use complete monthly cross-sections and mature training outcomes. A forecast key includes the security, formation date, horizon, model version and feature set. Check the training cutoff, availability and join cardinality. A missing realized price cannot remove a stock from a historical holding decision. Log gaps and keep all failed comparisons.

P3's probability vector sums to one. P4 may map it to expected returns using only previously matured class outcomes. In a full F15 ablation, exclude F15 from upstream models and downstream inputs together. Masking the final column alone leaves an indirect path.

A monthly conditional mean does not determine fixed-horizon log forecasts. P6 requires 1-, 5- and 20-session cumulative expected log returns from a common origin. Future historical work must train each forecast on mature labels, estimate the error covariance within training and use the same execution clock and risk constraints across baselines. Keep realized security returns and synthetic latent means distinct.

Report the comparison against the simplest competing model and against no trade. Report uncertainty, costs and turnover alongside performance. All intervals are exploratory. A positive result on one metric cannot rescue a failed primary test.
