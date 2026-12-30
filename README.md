# Alpha Lab · Research Hub and Shared Inputs

How do we compare factors using the same observations, decision times and return labels?

**Round two · 2026-12-30**

[Cross-project decisions](ROUND2_REVIEW.md) · [Shared protocol](ROUND2_PROTOCOL.md) · [Forecasting the size of short losses](ROUND2.md)

**P1 input validation · 2026-12-29**

The development panel covers 238 formation months. It includes 45 original factors, a 21-day volatility control and eight return horizons.

[Results and reproduction steps](RESULTS.md) · [Research plan](PLAN.md) · [Cross-project review](REVIEW.md)

[Data contract](CONTRACT.md) · [Study protocol](PROTOCOL.md)

## Project directory

| Project | Research question | First round |
|---|---|---|
| [P1 Shared Inputs](https://github.com/mengmeng12/alpha-research-inputs) | How do we compare factors using the same observations, decision times and return labels? | [238 formation months reconciled](https://github.com/mengmeng12/alpha-research-inputs/blob/main/RESULTS.md) |
| [P2 Market Microstructure and Execution](https://github.com/mengmeng12/microstructure-alpha) | How much of a price move can a trader capture after observing an order and waiting for execution? | [Two synthetic quote paths tested](https://github.com/mengmeng12/microstructure-alpha/blob/main/RESULTS.md) |
| [P3 Information-Theoretic Alpha](https://github.com/mengmeng12/information-theoretic-alpha) | Does the largest daily gain predict the distribution of next month’s returns after controlling for volatility over the same window? | [No clear incremental gain from F15](https://github.com/mengmeng12/information-theoretic-alpha/blob/main/RESULTS.md) |
| [P4 Dynamic Alpha Combination](https://github.com/mengmeng12/dynamic-alpha-combination) | When does screening out individually weak signals hurt a joint forecast? | [No clear winner between Ridge and Lasso](https://github.com/mengmeng12/dynamic-alpha-combination/blob/main/RESULTS.md) |
| [P5 Alpha Decay and Portfolio Choice](https://github.com/mengmeng12/alpha-decay-modeling) | What happens to turnover and net utility when a trader misjudges how long a forecast will remain useful? | [Synthetic holding policies compared](https://github.com/mengmeng12/alpha-decay-modeling/blob/main/RESULTS.md) |
| [P6 Multi-Horizon Alpha Deconvolution](https://github.com/mengmeng12/alpha-deconvolution) | Which parts of a daily return forecast can three cumulative forecasts identify? | [Three segment totals identified](https://github.com/mengmeng12/alpha-deconvolution/blob/main/RESULTS.md) |

The [original factor study](https://github.com/mengmeng12/alpha-factor-research) maintains the factor definitions and validation history. P1 manages the shared data contract and acceptance checks here.

## Run the tests

We used Python 3.13.5 with the versions in [requirements.txt](requirements.txt). The code and synthetic tests are public. The historical checks require an authorized local copy of the course data and the V2 archive.

```sh
python -B -m unittest discover -v
```
