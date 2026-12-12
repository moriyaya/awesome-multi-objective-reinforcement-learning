# Friday reading notes · 每周导读

[论文索引](README.md) · [中文入门](GUIDE.zh-CN.md) · [检索与核验标准](MAINTENANCE.md)

## 2026-12-12 · 首期

收录 70 篇工作，覆盖 9 个方向。按清单年份统计，2026 年有 40 篇，其中 12 篇已有正式出版记录，16 篇按会议日程或海报收录，1 篇按 workshop 收录，另有 11 篇预印本。

### 本期先读哪几篇

| 论文 | 值得带着读的问题 | 作者实现 |
|:---|:---|:---|
| [MPFT · ICML 2026](https://icml.cc/virtual/2026/poster/61374) | 从单目标极端策略出发，怎样沿前沿搜索并补齐稀疏区域？比较时记得计入初始化成本。 | [Code](https://github.com/zzy2048/MPFT-Framework) |
| [LLE-MORL · NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149916) | 利用策略参数与回报的局部关系做外推。若前沿不连续，邻域怎样选？ | [Code](https://github.com/AQQQQY/LLE_MORL) |
| [D³PO · NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149722) | 先保留各目标的学习信号，再引入权重。怎样区分延迟加权与多样性正则各自的贡献？ | [Code](https://github.com/TanmayAmbadkar/reward-decomposition) |
| [TRACE · 12 月 7 日上线 arXiv](https://arxiv.org/abs/2612.10778) | 两条策略的回报接近时，轨迹聚类能揭示哪些不同的行为？[MODeM 版本](https://modem2026.vub.ac.be/papers/MODeM_2026_paper_16.pdf)合并计数。 | [Code](https://github.com/ANTICIPATE-SBO/trace) |

**对照阅读**　[Hindsight Preference Replay](https://arxiv.org/abs/2601.11604) 报告了在部分环境上的收益。[后续研究](https://arxiv.org/abs/2609.26918) 探讨偏好覆盖收缩。两者都是预印本。先核对缓冲区重标记规则、偏好采样和任务，再比较超体积与期望效用。

**代码状态**　38 篇链接到可见作者实现，2 篇另附共享库实现。[PROMO](https://amrmousa.com/promo/) 的项目页仍标明代码待发布。首期检查了代码目录，未逐篇复现实验。
