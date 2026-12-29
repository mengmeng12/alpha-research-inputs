# P1 · 共享研究输入与项目进度

如何让所有因子实验使用相同的观测、决策时点和收益标签？

**2026-12-29 · 输入验收**　共享开发包已校验。238 个形成月，45 个原始因子与同窗波动率，8 个收益期限。

[首轮结果与复现命令](RESULTS.md) · [跨组审查](https://github.com/mengmeng12/alpha-research-inputs/blob/main/REVIEW.md)

[研究计划](PLAN.md) · [输入契约](https://github.com/mengmeng12/alpha-research-inputs/blob/main/CONTRACT.md) · [研究协议](https://github.com/mengmeng12/alpha-research-inputs/blob/main/PROTOCOL.md)

## 六组进度

| 项目 | 问题 | 阶段 |
|---|---|---|
| [P1 共享研究输入与项目进度](https://github.com/mengmeng12/alpha-research-inputs) | 如何让所有因子实验使用相同的观测、决策时点和收益标签？ | 238 月交接通过 |
| [P2 订单流与交易成本](https://github.com/mengmeng12/microstructure-alpha) | 同一笔订单的信息，在信号可见和交易执行之间还能保留多少？ | 两条合成报价路径 |
| [P3 因子的条件信息](https://github.com/mengmeng12/information-theoretic-alpha) | 控制同窗口波动率后，极端上涨幅度还能帮助预测下一期收益分布吗？ | 开发期未证实 F15 增量 |
| [P4 弱信号与因子组合](https://github.com/mengmeng12/dynamic-alpha-combination) | 删除单独表现弱的信号，会损失多少联合预测能力？ | 合成实验未分出优胜 |
| [P5 信号衰减与持仓](https://github.com/mengmeng12/alpha-decay-modeling) | 当估错预测的有效期限，仓位、换手和净效用会如何变化？ | 合成持仓试验完成 |
| [P6 多期限预测的可识别性](https://github.com/mengmeng12/alpha-deconvolution) | 只有三个累计预测时，哪些分段收益可以识别，哪些取决于先验？ | 三段可识别，逐日不可识别 |

[原始因子研究](https://github.com/mengmeng12/alpha-factor-research) 继续独立维护。P1 在这里统一管理交接和验收。

## 本地复核

本轮使用 Python 3.13.5，依赖版本见 [requirements.txt](requirements.txt)。代码和合成测试公开，授权的课程数据与本地交付包不公开。

```sh
python -B -m unittest discover -v
```
