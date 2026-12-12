# 多目标强化学习怎么读

[英文论文索引](README.md) · [每周更新](CHANGELOG.md) · [可筛选表格](papers.csv)

先想一个问题。机器人既要跑得快，又要省电。如果部署时才知道用户更在意哪一项，训练结束时应该交付一个策略、一组策略，还是一个能接收偏好的模型？

<a name="example"></a>

## 为什么调权重会漏掉策略

![四个候选策略的速度与能效得分](assets/trade-offs.svg)

只在图中四个固定策略里选择，两个分数都是越高越好。B 的速度和能效都高于 D，所以可以淘汰 D。A、B、C 之间各有得失，构成这组候选的 Pareto 前沿。

给速度的权重为 $w$，给能效的权重为 $1-w$，其中 $0 \leq w \leq 1$。

| 策略 | 速度 | 能效 | 加权分 | 两项中的较低分 |
|:---:|---:|---:|:---:|---:|
| A | 2 | 9 | $9-7w$ | 2 |
| B | 5 | 5 | $5$ | **5** |
| C | 9 | 2 | $2+7w$ | 2 |
| D | 3 | 4 | $4-w$ | 3 |

A 和 C 的加权分相加恒等于 11，所以至少一个得分不低于 5.5。无论权重网格多密，B 的 5 分都不会胜出。如果用户想让表现较差的那一项尽可能好，B 就是首选。**先问用户怎样评价结果，再决定要覆盖哪些策略。**

这个结论依赖候选集合。如果允许每回合开始时以相同概率选择 A 或 C，期望向量是 (5.5, 5.5)，它在期望意义上支配 B。可每次实际执行时，A 和 C 各有一项只有 2 分。由此可以理解两种常见目标。

- **SER** 先求期望回报向量，再算效用。对这个混合策略取两项的最小值，得到 5.5。
- **ESR** 先为每回合算效用，再取期望。同样取最小值，得到 2。

对固定的线性效用，两种顺序等价。非线性效用下要检查论文的定义。可对照 [Hayes 等人的实用指南](https://link.springer.com/article/10.1007/s10458-022-09552-y)、[策略空间与凸性](https://openreview.net/forum?id=TjEzIsyEsQ6) 和 [AETDICE](https://neurips.cc/virtual/2026/poster/150928)。

## 按研究问题选第一组论文

| 想弄清楚的问题 | 建议阅读顺序 | 读完后试着回答 |
|:---|:---|:---|
| 怎样用更少的环境交互找到一组策略？ | [PG-MORL](https://proceedings.mlr.press/v119/xu20h.html) → [C-MORL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/adb77ecc8ba1c2d3135c86a46b8f2496-Abstract-Conference.html) → [MPFT](https://icml.cc/virtual/2026/poster/61374) → [LLE-MORL](https://neurips.cc/virtual/2026/poster/149916) | 分别在哪个空间找下一批解？初始化、补齐稀疏区和微调各花了多少样本？ |
| 单个网络怎样响应偏好？ | [Envelope](https://proceedings.neurips.cc/paper/2019/hash/4a46fbfca3f1465a27b210f4bdfe6ab3-Abstract.html) → [PCN](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p1110.pdf) → [D³PO](https://neurips.cc/virtual/2026/poster/149722) | 输入是权重还是目标回报？不同输入会不会产生相同行为？ |
| 有约束时，哪些目标可以交换？ | [CoMOGA](https://proceedings.iclr.cc/paper_files/paper/2025/hash/59ddfff7979b43f54690fa986c0e5138-Abstract-Conference.html) → [LPPG-RL](https://ojs.aaai.org/index.php/AAAI/article/view/39689) → [BECON](https://neurips.cc/virtual/2026/poster/153172) | 预算约束、优先级和随时间变化的偏好分别怎样影响策略选择？ |
| 只有离线轨迹时能学到什么？ | [PEDA](https://github.com/baitingzbt/PEDA) → [MODULI](https://proceedings.mlr.press/v267/yuan25n.html) → [FP²](https://neurips.cc/virtual/2026/poster/150940) | 测试时变的是偏好、任务还是奖励目标？训练数据覆盖了哪些区域？ |

## 第一个小实验

1. 在 [Deep Sea Treasure](https://mo-gymnasium.farama.org/environments/deep-sea-treasure/) 中，横轴画宝藏价值，纵轴画时间奖励。时间是成本，先统一方向再判支配关系。记录环境版本、折扣因子和是否截断。
2. 先用可达宝藏的最短路线组成候选集。固定同一集合，对 101 个等距权重分别求加权最优，保留所有并列解，标出始终没有被选中的非支配点。
3. 用 [MORL-Baselines](https://github.com/LucasAlegre/morl-baselines) 里的 Pareto Q-learning 和 PCN 做第二轮比较。控制总环境步数，单独记录评估步数和种子。把两种方法返回的策略都投到同一坐标系里。
4. 比较超体积（HV）时固定归一化与参考点，比较期望效用时固定效用函数和测试偏好分布。再逐个检查偏好变化时行为能否按预期变化。可对照 [基准工具论文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/4aa8891583f07ae200ba07843954caeb-Abstract.html) 与 [可控性研究](https://arxiv.org/abs/2605.10585)。

## 每周精读时记这五件事

- **输入与输出**。训练和部署时各知道哪些偏好？输出一条策略、一个策略集，还是条件策略？
- **优化目标**。奖励向量怎样聚合？是否允许随机混合？约束是逐步还是累计？
- **核心改动**。写下改动发生在哪一步，以及最能隔离该改动的消融实验。
- **公平比较**。记录环境、总交互量、离线数据、训练种子、HV 参考点、偏好分布和约束违反率。
- **可复现性**。保存作者仓库版本、运行命令和缺失文件。首页的 Code 仅表示已见到实现文件。

[回到论文索引](README.md#papers)
