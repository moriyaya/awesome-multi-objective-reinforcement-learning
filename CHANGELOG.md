# Friday reading notes · 每周导读

[论文索引](README.md) · [中文入门](GUIDE.zh-CN.md) · [检索与核验标准](MAINTENANCE.md)

## 2026-12-18 · 前沿覆盖更广，策略就更符合用户偏好吗？

新增 20 篇，其中 3 篇为 12 月首次提交至 arXiv 的多奖励对齐预印本，另 17 篇为往期补录。更新 9 条已有记录。全库现有 90 篇，48 篇附可核验的作者实现。

### 本期先读哪几篇

| 论文 | 方法与可比较的实验 | 作者实现 |
|:---|:---|:---|
| [HERO](https://openreview.net/forum?id=JiB1QW887M) · [DAI 2026 已接收](https://adai.ai/dai/2026/accepted-papers.html) | 初始化时借用邻近策略的经验，帮助效用落后的策略追上来。扩展前沿时，优先探索可能带来更大超体积增益的方向。对照 [MPFT](https://proceedings.mlr.press/v306/zhao26b.html)，把初始化计入总交互预算，再分别关闭这两个机制，哪一步更省样本？ | — |
| [GraphAllocBench · MODeM 2026 工作坊](https://modem2026.vub.ac.be/papers/MODeM_2026_paper_2.pdf) | 在城市资源分配中，提高某个目标的权重，其回报也会随之上升吗？选两个超体积接近的模型，用同一批偏好测试。比较非支配解占比和权重与回报的秩相关性（Ordering Score）。 | [Code](https://github.com/jzh001/GraphAllocBench) |
| [PowerRL · 12 月 11 日预印本](https://arxiv.org/abs/2612.17821) | 用凹幂效用调整优势估计，让得分落后的目标获得更多训练信号。固定训练预算，与线性加权对照。逐步提高节省开销的权重，记录回答准确率和生成长度如何变化。 | [Code](https://github.com/xuecheng02/PowerRL) |

**可以先做的小实验**　沿用封面机器人的例子。让速度权重从 0.2 升到 0.5、0.8，节能权重相应降低。假设模型 A 依次给出（速度，节能）得分 (2, 8)、(5, 5)、(8, 2)，模型 B 按相反顺序给出这三组得分。以 (0, 0) 为参考点，两者超体积都是 37。按 [GraphAllocBench 附录 C](https://arxiv.org/abs/2601.20753) 的算法，A 的 Ordering Score 是 1，B 是 0。用户越想跑快，B 反而跑得越慢。以上为手算示例。

**发表与代码**　6 篇 ICML 2026 论文已从会议日程更新为[正式论文集](https://proceedings.mlr.press/v306/)。补上了 [MPFT](https://arxiv.org/abs/2508.02217) 和 [LLE-MORL](https://arxiv.org/abs/2506.04022) 的预印本入口，核实了 [BECON](https://github.com/trongducKT/BECON) 和 [PAPO](https://github.com/xiangchi-yuan/papo) 的作者实现。MPFT 原代码地址复查返回 404，暂未找到作者确认的新地址，已撤下失效链接。[CoPro](https://proceedings.mlr.press/v306/li26ga.html) 的匿名仓库访问返回 403，暂未标为 Code。[ParetoSlider](https://github.com/Shelley-Golan/ParetoSlider) 的实现目前仅覆盖文生图。本期核对了源码目录，未复现实验。

## 2026-12-12 · 首期

收录 70 篇工作，覆盖 9 个方向。按清单年份统计，2026 年有 40 篇，其中 12 篇已有正式出版记录，16 篇按会议日程或海报收录，1 篇按 workshop 收录，另有 11 篇预印本。

### 本期先读哪几篇

| 论文 | 值得带着读的问题 | 作者实现 |
|:---|:---|:---|
| [MPFT · ICML 2026](https://icml.cc/virtual/2026/poster/61374) | 从单目标极端策略出发，怎样沿前沿搜索并补齐稀疏区域？比较时记得计入初始化成本。 | 原链接于 12 月 18 日复查时返回 404 |
| [LLE-MORL · NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149916) | 利用策略参数与回报的局部关系做外推。若前沿不连续，邻域怎样选？ | [Code](https://github.com/AQQQQY/LLE_MORL) |
| [D³PO · NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149722) | 先保留各目标的学习信号，再引入权重。怎样区分延迟加权与多样性正则各自的贡献？ | [Code](https://github.com/TanmayAmbadkar/reward-decomposition) |
| [TRACE · 12 月 7 日上线 arXiv](https://arxiv.org/abs/2612.10778) | 两条策略的回报接近时，轨迹聚类能揭示哪些不同的行为？[MODeM 版本](https://modem2026.vub.ac.be/papers/MODeM_2026_paper_16.pdf)合并计数。 | [Code](https://github.com/ANTICIPATE-SBO/trace) |

**对照阅读**　[Hindsight Preference Replay](https://arxiv.org/abs/2601.11604) 报告了在部分环境上的收益。[后续研究](https://arxiv.org/abs/2609.26918) 探讨偏好覆盖收缩。两者都是预印本。先核对缓冲区重标记规则、偏好采样和任务，再比较超体积与期望效用。

**代码状态**　38 篇链接到可见作者实现，2 篇另附共享库实现。[PROMO](https://amrmousa.com/promo/) 的项目页仍标明代码待发布。首期检查了代码目录，未逐篇复现实验。
