<div align="center">

<a name="index"></a>

# Awesome Multi-Objective Reinforcement Learning

<!-- stats -->

[![Papers](https://img.shields.io/badge/Papers-90-18796F?style=flat-square&labelColor=183047)](#papers) [![2026](https://img.shields.io/badge/2026-58-18796F?style=flat-square&labelColor=183047)](#papers) [![Code](https://img.shields.io/badge/Code-48-18796F?style=flat-square&labelColor=183047)](#resources)

<!-- /stats -->

<img src="assets/morl-gaits.png" width="100%" alt="One quadruped illustrates three preferences, from an energy-saving walk through a balanced trot to a high-speed bound. Colored markers link each preference to its gait.">

*One robot, two objectives. How should its gait change as speed takes priority over energy efficiency?*

**[Papers](#papers)** &ensp; · &ensp; **[Benchmarks &amp; code](#resources)** &ensp; · &ensp; **[Friday updates](CHANGELOG.md)** &ensp; · &ensp; **[CSV](papers.csv)** &ensp; · &ensp; **[中文导读](GUIDE.zh-CN.md)**

</div>

## Where to start

The cover illustrates how preferences can shape behavior. Explore [preference-conditioned locomotion in PROMO](https://arxiv.org/abs/2610.01260) or [work through a four-policy example](GUIDE.zh-CN.md#example).

| Your question | Reading path |
|:---|:---|
| Which policies are worth keeping? | [Surveys](#start) → [Pareto front discovery](#front) → [Decision theory and risk](#theory) |
| Can one model serve different users? | [Preferences](#pref) → [Offline learning](#offline) → [Constraints and priorities](#limits) |
| Does the trade-off survive deployment? | [Evaluation](#eval) → [Control and multiple agents](#apps) → [Multi-reward alignment](#alignment) |

**First comparison.** [PG-MORL](https://proceedings.mlr.press/v119/xu20h.html) evolves a population. [MPFT](https://proceedings.mlr.press/v306/zhao26b.html) tracks the front from extreme policies. [LLE-MORL](https://neurips.cc/virtual/2026/poster/149916) extrapolates between nearby solutions. Compare the environment interactions each method spends to reach a similar spread of returns.

## Papers

<!-- date -->

Last update · **2026-12-18** &ensp; [What changed](CHANGELOG.md)

<!-- /date -->

<details>
<summary>Scope, publication status and code labels</summary>

Each work appears once. The main tracks cover sequential decisions with explicit trade-offs between returns. The last track separates related multi-reward alignment work. A weighted reward alone does not establish that a paper studies those trade-offs.

A linked title leads to the publication, conference page or preprint. **Accepted** indicates confirmed acceptance pending a verified proceedings entry. **Program** and **poster** refer to an official conference listing. **Workshop** and **preprint** are identified separately. The year follows the cited venue or, for preprints, first posting. A later arXiv upload of an older article does not count as a new paper.

**Code** links to an author implementation with visible source files. **Library** links to a relevant implementation in a shared toolkit. **Repository** denotes a partial release, **Project** a project page, **Announced** a promised release, and **On request** author-mediated access. **—** means no verified implementation link is listed. Code availability does not imply successful reproduction.

</details>

<!-- catalog -->

<a name="start"></a>

### Surveys and foundations

What should a learning algorithm return when preferences are unknown?

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [Multi-objective reinforcement learning: a comprehensive survey of theories, algorithms, benchmarks and applications](https://doi.org/10.1080/21642583.2026.2672169)<br>**Systems Science & Control Engineering** · Compare theory, algorithms and applications. | — |
| 2024 | [Multi-Objective Reinforcement Learning Based on Decomposition: A Taxonomy and Framework](https://www.jair.org/index.php/jair/article/view/15702)<br>**JAIR** · Break one vector problem into scalar subproblems. | [Library](https://github.com/LucasAlegre/morl-baselines/blob/main/morl_baselines/multi_policy/morld/morld.py) |
| 2022 | [A practical guide to multi-objective reinforcement learning and planning](https://link.springer.com/article/10.1007/s10458-022-09552-y)<br>**AAMAS Journal** · Choose a solution concept from the decision maker’s utility. | [arXiv](https://arxiv.org/abs/2103.09568)<br>— |
| 2013 | [A Survey of Multi-Objective Sequential Decision-Making](https://www.jair.org/index.php/jair/article/view/10836)<br>**JAIR** · When is one policy enough? When do we need a set? | — |

[↑ Index](#index)

<a name="front"></a>

### Pareto front discovery

Compare populations, local search and policy sets under the same interaction budget.

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [HERO: Hypervolume-guided Exploration and Utility Gap Rescue Optimization for Multi-Objective Reinforcement Learning](https://openreview.net/forum?id=JiB1QW887M)<br>**DAI** (accepted) · HERO targets utility gaps at initialization, then prioritizes directions with high potential hypervolume gains. | — |
| 2026 | [Population-Free Pareto Tracking for Sample-Efficient Multi-Policy MORL](https://proceedings.mlr.press/v306/zhao26b.html)<br>**ICML** · MPFT starts at extreme policies and fills sparse regions. | [arXiv](https://arxiv.org/abs/2508.02217)<br>— |
| 2026 | [Local Policy Manifolds for Efficient Multi-Objective Reinforcement Learning](https://neurips.cc/virtual/2026/poster/149916)<br>**NeurIPS** (poster) · LLE-MORL extrapolates locally from policies and returns. | [arXiv](https://arxiv.org/abs/2506.04022)<br>[Code](https://github.com/AQQQQY/LLE_MORL) |
| 2025 | [Pareto Set Learning for Multi-Objective Reinforcement Learning](https://ojs.aaai.org/index.php/AAAI/article/view/34068)<br>**AAAI** · PSL-MORL uses a hypernetwork to generate policy parameters for each decomposition weight. | [arXiv](https://arxiv.org/abs/2501.06773)<br>— |
| 2025 | [Divide and Conquer: Provably Unveiling the Pareto Front with Multi-Objective Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2025/pdfs/p1774.pdf)<br>**AAMAS** · IPRO uses constrained single-objective oracles. | [arXiv](https://arxiv.org/abs/2402.07182)<br>[Code](https://github.com/wilrop/ipro) |
| 2025 | [Efficient Discovery of Pareto Front for Multi-Objective Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/adb77ecc8ba1c2d3135c86a46b8f2496-Abstract-Conference.html)<br>**ICLR** · C-MORL separates frontier discovery into two stages. | [arXiv](https://arxiv.org/abs/2410.02236)<br>[Code](https://github.com/RuohLiuq/C-MORL) |
| 2024 | [PA2D-MORL: Pareto Ascent Directional Decomposition Based Multi-Objective Reinforcement Learning](https://ojs.aaai.org/index.php/AAAI/article/view/29148)<br>**AAAI** · Compare Pareto ascent with scalar subproblems. | [arXiv](https://arxiv.org/abs/2603.19579)<br>— |
| 2024 | [Demonstration-Guided Multi-Objective Reinforcement Learning](https://openreview.net/forum?id=FQAgFgkaFG)<br>**TMLR** · Use demonstrations to guide policy search. | [arXiv](https://arxiv.org/abs/2404.03997)<br>[Code](https://github.com/MORL12345/DG-MORL) |
| 2023 | [Sample-Efficient Multi-Objective Learning via Generalized Policy Improvement Prioritization](https://www.ifaamas.org/Proceedings/aamas2023/pdfs/p2003.pdf)<br>**AAMAS** · GPI-PD reuses policies to guide which experiences to replay. | [Library](https://github.com/LucasAlegre/morl-baselines/blob/main/morl_baselines/multi_policy/gpi_pd/gpi_pd.py) |
| 2020 | [Prediction-Guided Multi-Objective Reinforcement Learning for Continuous Robot Control](https://proceedings.mlr.press/v119/xu20h.html)<br>**ICML** · PG-MORL predicts how training will move a population. | [Code](https://github.com/mit-gfx/PGMORL) |
| 2014 | [Multi-Objective Reinforcement Learning using Sets of Pareto Dominating Policies](https://www.jmlr.org/papers/v15/vanmoffaert14a.html)<br>**JMLR** · Pareto Q-learning stores sets of return vectors. | — |

[↑ Index](#index)

<a name="pref"></a>

### Preferences and adaptation

How does a policy respond to weights, desired returns or human feedback?

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [Utility-Based Soft Masking for Continual Multi-Objective Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/FXDN3629.pdf)<br>**AAMAS** · Use soft masks to limit forgetting as nonlinear utilities change. | [Code](https://gitlab.liris.cnrs.fr/acceler-ai/UBSM) |
| 2026 | [Learning the Value Systems of Societies with Preference-based Multi-objective Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/NLVD8864.pdf)<br>**AAMAS** · Infer shared reward features and groups of preferences from pairwise comparisons. | [arXiv](https://arxiv.org/abs/2602.08835)<br>[Code](https://github.com/andresh26-uam/ValueLearningInMOMDP/tree/AAMAS2026) |
| 2026 | [A Reward-Free Viewpoint on Multi-Objective Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/54e12eaf098fa4eaeb215e6ff66c0abe-Abstract-Conference.html)<br>**ICLR** · MORL-FB separates exploration from reward selection. | [arXiv](https://arxiv.org/abs/2604.24532)<br>[Code](https://github.com/rl-bandits-lab/MORL-FB) |
| 2026 | [Human-in-the-Loop Policy Optimization for Preference-Based Multi-Objective Reinforcement Learning](https://proceedings.mlr.press/v306/hu26am.html)<br>**ICML** · Elicit feedback while searching for suitable policies. | — |
| 2026 | [Preference Conditioned Multi-Objective Reinforcement Learning: Decomposed, Diversity-Driven Policy Optimization](https://neurips.cc/virtual/2026/poster/149722)<br>**NeurIPS** (poster) · D³PO delays weighting until after per-objective updates are stabilized. | [arXiv](https://arxiv.org/abs/2602.07764)<br>[Code](https://github.com/TanmayAmbadkar/reward-decomposition) |
| 2026 | [A Single Deep Preference-Conditioned Policy for Learning Pareto Coverage Sets](https://neurips.cc/virtual/2026/poster/150514)<br>**NeurIPS** (poster) · CMDPI studies how one policy can cover a range of preferences. | [arXiv](https://arxiv.org/abs/2605.08946)<br>[Code](https://github.com/4kubo/cmdpi-morl) |
| 2026 | [Multi-Objective Reinforcement Learning Using Routed Ensembles and Trajectory Attribution](https://neurips.cc/virtual/2026/poster/154005)<br>**NeurIPS** (poster) · Route preferences to experts and attribute trajectories. | [arXiv](https://arxiv.org/abs/2610.35733)<br>[Code](https://github.com/VirtuosoResearch/Multi-objective-reinforcement-learning-code) |
| 2026 | [Auction-Based Online Policy Adaptation for Evolving Objectives](https://neurips.cc/virtual/2026/poster/153035)<br>**NeurIPS** (poster) · Let modular policies bid for actions as goals appear and disappear. | [arXiv](https://arxiv.org/abs/2604.02151)<br>— |
| 2026 | [Momba: Network Modernization Improves Multi-Objective Reinforcement Learning](https://rlj.org/papers/tafa2026momba)<br>**RLJ / RLC** · Momba isolates the role of network architecture. | [arXiv](https://arxiv.org/abs/2608.07180)<br>[Code](https://github.com/adamstafa/momba) |
| 2026 | [On Preference Coverage Collapse from Hindsight Relabeling in Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2609.26918)<br>**arXiv** (preprint) · When does relabeling reduce the range of learned preferences? | — |
| 2026 | [Hindsight Preference Replay Improves Preference-Conditioned Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2601.11604)<br>**arXiv** (preprint) · HPR-CAPQL reuses trajectories under hindsight preferences. | — |
| 2025 | [Reward Dimension Reduction for Scalable Multi-Objective Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0fb3f8550a7624c4693388a2cbd55e1e-Abstract-Conference.html)<br>**ICLR** · Compress the reward space as objective count grows. | [Code](https://github.com/Giseung-Park/Dimension-Reduction-MORL) |
| 2025 | [On Generalization Across Environments In Multi-Objective Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c97d5a0a332ac6a8e4836de20462c576-Abstract-Conference.html)<br>**ICLR** · Test transfer to environments outside the training set. | — |
| 2025 | [COLA: Towards Efficient Multi-Objective Reinforcement Learning with Conflict Objective Regularization in Latent Space](https://proceedings.neurips.cc/paper_files/paper/2025/hash/745aab792345825f8b4b6219aaf285fe-Abstract-Conference.html)<br>**NeurIPS** · Regularize conflicting objectives in a latent representation. | [Code](https://github.com/yeshenpy/COLA) |
| 2024 | [Conciliator steering: Imposing user preference in multi-objective reinforcement learning](https://openreview.net/forum?id=XAD2kcBS50)<br>**TMLR** · Steer the policy using a user preference. | [Code](https://github.com/helsinki-sda-group/conciliator) |
| 2022 | [Pareto Conditioned Networks](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p1110.pdf)<br>**AAMAS** · PCN conditions actions on a target return and horizon. | [Code](https://github.com/mathieu-reymond/pareto-conditioned-networks) |
| 2019 | [A Generalized Algorithm for Multi-Objective Reinforcement Learning and Policy Adaptation](https://proceedings.neurips.cc/paper/2019/hash/4a46fbfca3f1465a27b210f4bdfe6ab3-Abstract.html)<br>**NeurIPS** · Envelope Q-learning adapts to changing preferences. | [arXiv](https://arxiv.org/abs/1908.08342)<br>[Code](https://github.com/RunzheYang/MORL) |

[↑ Index](#index)

<a name="limits"></a>

### Constraints and priorities

Distinguish a feasibility budget, a strict priority order and a worst-objective criterion.

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [LPPG-RL: Lexicographically Projected Policy Gradient Reinforcement Learning with Subproblem Exploration](https://ojs.aaai.org/index.php/AAAI/article/view/39689)<br>**AAAI** · Project gradients to protect higher priorities. | [Code](https://github.com/qiuruiyu/LPPG-RL) |
| 2026 | [Constrained Multi-Objective Reinforcement Learning with Max-Min Criterion](https://proceedings.mlr.press/v306/park26o.html)<br>**ICML** · Optimize the worst objective subject to constraints. | [arXiv](https://arxiv.org/abs/2605.31388)<br>[Code](https://github.com/Giseung-Park/Constrained-Maxmin-MORL) |
| 2026 | [Learning from Comparison: Constrained Projection Policy Optimization for Pareto-Front Improvement](https://proceedings.mlr.press/v306/li26ga.html)<br>**ICML** · CoPro reweights sampled candidates under constraints and fits a policy to the resulting distribution. | — |
| 2026 | [BECON: Belief-Conditioned Constrained Multi-Objective Reinforcement Learning under Drifting Preferences and Budgets](https://neurips.cc/virtual/2026/poster/153172)<br>**NeurIPS** (poster) · BECON infers changing preferences and budgets from imperfect signals. | [arXiv](https://arxiv.org/abs/2611.12053)<br>[Code](https://github.com/trongducKT/BECON) |
| 2026 | [Preference-Conditioned Group-Relative Policy Optimization for Terminally Constrained Multi-Objective Control](https://arxiv.org/abs/2610.41884)<br>**arXiv** (preprint) · Control a final state under a range of preferences. | — |
| 2026 | [Safe Multi-Objective Reinforcement Learning: Zero Constraint Violation and Primal-Averaging Convergence](https://arxiv.org/abs/2610.39409)<br>**arXiv** (preprint) · Study safety guarantees throughout exploration. | — |
| 2026 | [Multi-Objective Constraint Inference using Inverse reinforcement learning](https://arxiv.org/abs/2605.06951)<br>**arXiv** (preprint) · Infer shared constraints and individual preferences from demonstrations by different experts. | — |
| 2025 | [Conflict-Averse Gradient Aggregation for Constrained Multi-Objective Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/59ddfff7979b43f54690fa986c0e5138-Abstract-Conference.html)<br>**ICLR** · CoMOGA combines objective gradients under safety constraints. | [arXiv](https://arxiv.org/abs/2403.00282)<br>— |
| 2025 | [Multi-objective Linear Reinforcement Learning with Lexicographic Rewards](https://proceedings.mlr.press/v267/xue25a.html)<br>**ICML** · Learn with ordered priorities in linear settings. | — |
| 2025 | [Safe and Balanced: A Framework for Constrained Multi-Objective Reinforcement Learning](https://doi.org/10.1109/TPAMI.2025.3528944)<br>**IEEE TPAMI** · Balance multiple objectives under explicit constraints. | [Code](https://github.com/SAIL-Research-Lab/CMORL) |
| 2025 | [Learning Fair Pareto-Optimal Policies in Multi-Objective Reinforcement Learning](https://rlj.org/papers/siddique2025learning)<br>**RLJ / RLC** · How does the choice of welfare function change which Pareto policies count as fair? | [arXiv](https://arxiv.org/abs/2606.18111)<br>— |
| 2024 | [The Max-Min Formulation of Multi-Objective Reinforcement Learning: From Theory to a Model-Free Algorithm](https://proceedings.mlr.press/v235/park24b.html)<br>**ICML** · Study fairness through the minimum return. | [Code](https://github.com/Giseung-Park/Maxmin-MORL) |
| 2022 | [Lexicographic Multi-Objective Reinforcement Learning](https://www.ijcai.org/proceedings/2022/476)<br>**IJCAI** · Optimize objectives in an explicit priority order. | [Code](https://github.com/lrhammond/lmorl) |

[↑ Index](#index)

<a name="offline"></a>

### Offline learning

What trade-offs can a fixed dataset support when preferences arrive later?

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [TORA: Train Once, Realign Anytime for Offline Multi-Objective Reinforcement Learning](https://ojs.aaai.org/index.php/AAAI/article/view/41095)<br>**AAAI** · Adapt to preferences at deployment using a fixed dataset. | [Code](https://github.com/WeichenLi1223/TORA-Train-Once-Realign-Anytime-for-Offline-Multi-Objective-Reinforcement-Learning) |
| 2026 | [Foundation Pareto Flow Policy for Multi-Objective Reinforcement Learning](https://neurips.cc/virtual/2026/poster/150940)<br>**NeurIPS** (poster) · FP² transfers a flow policy to new tasks and objectives. | [arXiv](https://arxiv.org/abs/2611.19825)<br>[Code](https://github.com/FibonacciRabbit/FP2) |
| 2026 | [AETDICE: Unified Framework and Offline Optimization for Nonlinear Multi-Objective RL](https://neurips.cc/virtual/2026/poster/150928)<br>**NeurIPS** (poster) · AETDICE treats nonlinear utility before and after expectation. | [arXiv](https://arxiv.org/abs/2606.31178)<br>[Code](https://github.com/githubProjectAccount1/AETDICE-morl) |
| 2026 | [Post-Selection-Safe Pessimistic Utilities for Offline Multi-Objective Reinforcement Learning](https://neurips.cc/virtual/2026/poster/150460)<br>**NeurIPS** (poster) · Bound utility after reusing a dataset to select a policy. | — |
| 2025 | [MODULI: Unlocking Preference Generalization via Diffusion Models for Offline Multi-Objective Reinforcement Learning](https://proceedings.mlr.press/v267/yuan25n.html)<br>**ICML** · Use diffusion to generalize across preferences. | [Code](https://github.com/pickxiguapi/MODULI) |
| 2025 | [FairDICE: Fairness-Driven Offline Multi-Objective Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0b42dd45aa4c23d3a307980c87fd87f0-Abstract-Conference.html)<br>**NeurIPS** · Optimize a fairness criterion from offline trajectories. | [Code](https://github.com/ku-dmlab/FairDICE) |
| 2024 | [An Offline Adaptation Framework for Constrained Multi-Objective Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fdb11be1acf5e3724737dd585e590146-Abstract-Conference.html)<br>**NeurIPS** · Adapt an offline policy while respecting constraints. | — |
| 2023 | [Scaling Pareto-Efficient Decision Making via Offline Multi-Objective RL](https://openreview.net/forum?id=Ki4ocDm364)<br>**ICLR** · PEDA provides offline data and sequence models. | [arXiv](https://arxiv.org/abs/2305.00567)<br>[Code](https://github.com/baitingzbt/PEDA) |

[↑ Index](#index)

<a name="theory"></a>

### Theory and risk

Check which policy classes, feedback and utility functions each guarantee assumes.

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [Near-Minimax Multi-Objective RL under Predictable Adversarial Preferences and Preference-Free Exploration in Linear MDPs](https://proceedings.mlr.press/v306/hu26bc.html)<br>**ICML** · Compare online weights with preference-free exploration. | — |
| 2026 | [Time-Consistent Robust Multi-Objective Reinforcement Learning via a Bellman–Isaacs Weight-Adversary Recursion](https://proceedings.mlr.press/v306/hu26bd.html)<br>**ICML** · Allow the next weight to depend on the observed state. | — |
| 2026 | [Knothe-Rosenblatt Quantile Regression for Risk-sensitive Multi-objective Reinforcement Learning](https://proceedings.mlr.press/v306/yoo26c.html)<br>**ICML** · KR-IQN models risk in joint return distributions. | [Code](https://github.com/GwangPyo/risk_morl) |
| 2026 | [Breaking the Bias Barrier in Concave Multi-Objective Reinforcement Learning](https://neurips.cc/virtual/2026/poster/154531)<br>**NeurIPS** (poster) · Study estimation bias in concave utility optimization. | [arXiv](https://arxiv.org/abs/2603.08518)<br>— |
| 2026 | [Design Principles for Tabular Multi-Policy MORL in Infinite Horizons](https://rlj.org/papers/dalmeida2026design)<br>**RLJ / RLC** · Detect cycles and avoid discarding policies on the basis of spurious dominance. | — |
| 2026 | [Leveraging Reward Machines for Efficient Multi-Objective Reinforcement Learning](https://rlj.org/papers/aronis2026leveraging)<br>**RLJ / RLC** · Use reward machines to represent objectives that depend on past events. | [Code](https://github.com/panaro32/mo_reward_machines) |
| 2026 | [Stochastic Dominance Driven First-Order Policy Optimization for Multi-Objective Reinforcement Learning](https://proceedings.mlr.press/v337/kaya26a.html)<br>**UAI** · ORDO compares joint return distributions using stochastic dominance. | [Code](https://github.com/egecky/ordo) |
| 2026 | [Near-Minimax Sample Complexity for Multi-Objective Reinforcement Learning under Generative Models](https://arxiv.org/abs/2611.05562)<br>**arXiv** (preprint) · How many simulator samples suffice for every linear preference? | — |
| 2025 | [Multi-Objective Reinforcement Learning with Max-Min Criterion: A Game-Theoretic Approach](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7aad0cdc7e140778ad944f17a266e1bc-Abstract-Conference.html)<br>**NeurIPS** · View worst-objective optimization as a game. | — |
| 2024 | [Finite-Time Convergence and Sample Complexity of Actor-Critic Multi-Objective Reinforcement Learning](https://proceedings.mlr.press/v235/zhou24h.html)<br>**ICML** · Study finite-time actor–critic guarantees. | — |
| 2024 | [An Analytical Study of Utility Functions in Multi-Objective Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8e1419dfa476017e0ab5d1ac5813e297-Abstract-Conference.html)<br>**NeurIPS** · Relate the shape of utility to policy choice. | — |
| 2023 | [Multi-Objective Reinforcement Learning: Convexity, Stationarity and Pareto Optimality](https://openreview.net/forum?id=TjEzIsyEsQ6)<br>**ICLR** · Which returns can stationary policies reach? | — |

[↑ Index](#index)

<a name="eval"></a>

### Benchmarks and evaluation

Which behaviors can a set-level metric hide?

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [MORL4Water: A Modular Multi-Objective Reinforcement Learning Toolkit for Water Resource Management](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/VSUW5215.pdf)<br>**AAMAS** · Compare water management policies in the Nile and Susquehanna river basins. | [Code](https://github.com/osikazuzanna/morl4water) |
| 2026 | [MOMAland: A Set of Benchmarks for Multi-Objective Multi-Agent Reinforcement Learning](https://openreview.net/forum?id=vzHLRK0sSp)<br>**DMLR** · Benchmark objectives across multiple agents. | [arXiv](https://arxiv.org/abs/2407.16312)<br>[Code](https://github.com/Farama-Foundation/MOMAland) |
| 2026 | [MO-Playground: Massively Parallelized Multi-Objective Reinforcement Learning for Robotics](https://doi.org/10.1109/LRA.2026.3700381)<br>**IEEE RA-L** · Run parallel robot control environments. | [arXiv](https://arxiv.org/abs/2603.09237)<br>[Code](https://github.com/dynamicmobility/moplayground) |
| 2026 | [TRACE: Explaining Multi-Objective Reinforcement Learning Policies through Trajectory Clustering](https://modem2026.vub.ac.be/papers/MODeM_2026_paper_16.pdf)<br>**MODeM** (workshop) · Cluster trajectories. The workshop title is “TRACE: Trajectory Clustering for Explainability”. | [arXiv](https://arxiv.org/abs/2612.10778)<br>[Code](https://github.com/ANTICIPATE-SBO/trace) |
| 2026 | [GraphAllocBench: A Flexible Benchmark for Preference-Conditioned Multi-Objective Policy Learning](https://modem2026.vub.ac.be/papers/MODeM_2026_paper_2.pdf)<br>**MODeM** (workshop) · Check whether changing preference weights shifts resource allocations in the intended direction. | [arXiv](https://arxiv.org/abs/2601.20753)<br>[Code](https://github.com/jzh001/GraphAllocBench) |
| 2026 | [Objective-Behavior Alignment: Diagnostics for MORL Policy Selection](https://openreview.net/forum?id=hfnMLNCCYz)<br>**TMLR** · Inspect behavior that similar return vectors may hide. | [arXiv](https://arxiv.org/abs/2606.21321)<br>[Code](https://github.com/ffelten/Behavior-vs-Objective-Space) |
| 2026 | [TREX: Trajectory Explanations for Multi-objective Reinforcement Learning](https://doi.org/10.1007/978-3-032-45470-6_11)<br>**xAI** · Explain policies through trajectories. | [arXiv](https://arxiv.org/abs/2603.21988)<br>— |
| 2026 | [Command-Space Counterfactual Explanations for Pareto-Conditioned Reinforcement Learning](https://arxiv.org/abs/2608.14963)<br>**arXiv** (preprint) · Change the return command to explain a PCN action. | [Code](https://github.com/JoanikijChulev/Counterfactual-Explanations-for-Pareto-Conditioned-RL) |
| 2026 | [Controllability in preference-conditioned multi-objective reinforcement learning](https://arxiv.org/abs/2605.10585)<br>**arXiv** (preprint) · Does changing a preference move behavior in the desired direction? | — |
| 2023 | [A Toolkit for Reliable Benchmarking and Research in Multi-Objective Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/4aa8891583f07ae200ba07843954caeb-Abstract.html)<br>**NeurIPS Datasets and Benchmarks** · Pair MO-Gymnasium environments with MORL-Baselines. | [Code](https://github.com/LucasAlegre/morl-baselines) |

[↑ Index](#index)

<a name="apps"></a>

### Control and multiple agents

How do changing conditions and multiple agents affect deployment?

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [Achieving Equilibrium Under Utility Heterogeneity: An Agent-Attention Framework for Multi-Agent Multi-Objective Reinforcement Learning](https://ojs.aaai.org/index.php/AAAI/article/view/40196)<br>**AAAI** · Model differences in private utilities with attention over agents. | [arXiv](https://arxiv.org/abs/2511.08926)<br>— |
| 2026 | [Fairness in Cooperative Multi-objective Multi-agent Reinforcement Learning using Expected Utility](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/YPUN4596.pdf)<br>**AAMAS** · Evaluate fairness across agents and objectives using expected scalarized returns. | [Code](https://gitlab.com/chouakifares/fairness-in-cooperative-multi-objective-multi-agent-reinforcement-learning-using-expected-utility) |
| 2026 | [BoreaRL: A Multi-Objective Reinforcement Learning Environment for Climate-Adaptive Boreal Forest Management](https://proceedings.iclr.cc/paper_files/paper/2026/hash/63f2f854afe4905829a6df735aa1693b-Abstract-Conference.html)<br>**ICLR** · Compare carbon, energy and management outcomes in boreal forests. | [Code](https://github.com/kevinbdsouza/BoreaRL) |
| 2026 | [MORL-CA: Dynamic Multi-Objective Reinforcement Learning for Chlor-Alkali Process Optimization Under Time-Varying Conditions](https://www.ijcai.org/proceedings/2026/716)<br>**IJCAI AI4Tech** · Study changing preferences in process control. | [Code](https://github.com/hoshinojyunn/morl-ca-framework) |
| 2026 | [MOMA-AC: A preference-driven actor-critic framework for continuous multi-objective multi-agent reinforcement learning](https://doi.org/10.1016/j.neucom.2025.132032)<br>**Neurocomputing** · Study how agents coordinate continuous actions under different preferences. | [arXiv](https://arxiv.org/abs/2511.18181)<br>— |
| 2026 | [Adaptive Smooth Tchebycheff Attention for Multi-Objective Policy Optimization](https://roboticsproceedings.org/rss22/p134.html)<br>**RSS** · PASTA uses attention to adapt scalarization in robot control. | [arXiv](https://arxiv.org/abs/2605.12771)<br>[Code](https://github.com/AlejandroMllo/PASTA) |
| 2026 | [Preference-Guided Cooperation in Multi-Objective Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2610.35736)<br>**arXiv** (preprint) · Use local objective priorities to coordinate agents. | — |
| 2026 | [PROMO: Preference-conditioned Multi-Objective Reinforcement Learning for Quadrupedal Robots](https://arxiv.org/abs/2610.01260)<br>**arXiv** (preprint) · Tune quadruped locomotion preferences at runtime. | [Announced](https://amrmousa.com/promo/) |

[↑ Index](#index)

<a name="alignment"></a>

### Multi-reward alignment

Adjacent work on conflicting rewards in model training. These methods need not recover a Pareto front.

| Year | Paper and reading cue | Resources |
|:---:|:---|:---|
| 2026 | [Need-Aware Multi-Objective Reinforcement Learning for Emotionally Intelligent LLM Agents](https://neurips.cc/virtual/2026/poster/150564)<br>**NeurIPS** (poster) · Adapt dialogue objectives across turns. | [arXiv](https://arxiv.org/abs/2611.40462)<br>— |
| 2026 | [ParetoSlider: Diffusion Models Post-Training for Continuous Reward Control](https://neurips.cc/virtual/2026/oral/154173)<br>**NeurIPS** (program) · Vary reward weights at inference. The released code covers text-to-image generation. | [arXiv](https://arxiv.org/abs/2604.20816)<br>[Code](https://github.com/Shelley-Golan/ParetoSlider) |
| 2026 | [Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning](https://arxiv.org/abs/2612.11922)<br>**arXiv** (preprint) · Study multi-reward post-training without fixed exchange weights. | [Code](https://github.com/ma-xu/Harmony) |
| 2026 | [Priority-Preserving Advantage Aggregation for Multi-Reward Policy Optimization](https://arxiv.org/abs/2610.34862)<br>**arXiv** (preprint) · Can auxiliary rewards reverse a primary preference? | [Code](https://github.com/xiangchi-yuan/papo) |
| 2026 | [Learning Controllable Trade-offs in Language Models](https://arxiv.org/abs/2612.17821)<br>**arXiv** (preprint) · PowerRL uses concave power utilities to give lagging objectives more influence on advantages. | [Code](https://github.com/xuecheng02/PowerRL) |
| 2026 | [AudioMixdown: Specialize with Multi-Reward RL, Then Distill into One Video-to-Audio Generative Model](https://arxiv.org/abs/2612.16135)<br>**arXiv** (preprint) · Distill specialists that favor different audio rewards across domains. | [Project](https://sichenzhu.github.io/audiomixdown/) |
| 2026 | [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/abs/2612.01075)<br>**arXiv** (preprint) · Adjust relative reward weights separately from the strength of alignment to those rewards. | — |

[↑ Index](#index)

<!-- /catalog -->

## Resources

| Resource | First experiment |
|:---|:---|
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | Plot treasure value against time cost in [Deep Sea Treasure](https://mo-gymnasium.farama.org/environments/deep-sea-treasure/). |
| [MORL-Baselines](https://github.com/LucasAlegre/morl-baselines) | Compare a set-valued learner with a preference-conditioned policy. Keep the evaluation preferences fixed. |
| [PEDA and D4MORL](https://github.com/baitingzbt/PEDA) | Check how much of the test preference range the logged trajectories cover. |
| [MOMAland](https://github.com/Farama-Foundation/MOMAland) | Separate disagreements between agents from competing objectives for one agent. |
| [MO-Playground](https://github.com/dynamicmobility/moplayground) | Count simulator transitions as well as wall-clock time in parallel robotics tasks. |

[How entries are checked](MAINTENANCE.md) · [Suggest a paper](CONTRIBUTING.md) · [CC0 1.0](LICENSE) · [↑ Index](#index)

The dedication covers the original catalog and notes. Linked publications, software and datasets retain their own terms.
