# How this list is maintained

[Catalog](README.md) · [Reading notes](CHANGELOG.md) · [Suggest a paper](CONTRIBUTING.md)

## Friday review

The maintainer's Codex schedule runs on Fridays at 10:00 Asia/Shanghai. It searches for studies, verifies venues and code, then publishes verified changes to main. The GitHub workflow separately validates the catalog and checks links. Missing pages (404 or 410) fail the check. Other HTTP errors, browser challenges and timeouts are reported for manual review. A quiet week leaves the repository unchanged.

1. Read the current remote catalog and latest notes. Search from the earlier of the last update and 30 days ago, including revised papers. Check older entries for delayed proceedings, new implementations and title changes.
2. Use [arXiv](https://arxiv.org/), [Crossref](https://search.crossref.org/), [OpenReview](https://openreview.net/), official venues and author pages. Search title and abstract variants of multi-objective / multiobjective reinforcement learning, MORL, MOMDP, MOMARL, preference-conditioned policies, Pareto coverage, policy sets, nonlinear utility, vector rewards and lexicographic RL. Cross-check ICLR, ICML, NeurIPS, AAAI, IJCAI, AAMAS, RLC, GECCO, TMLR, JAIR and relevant journals.
3. Include sequential decision problems that explicitly study several returns, preferences, priorities or trade-offs, plus dedicated theory, tools, datasets and evaluation. Keep multi-reward post-training separate. Exclude generic multi-task RL, single-objective constraints alone and static optimization without a substantive MORL link.
4. Match DOI, version-free arXiv ID, normalized title and authors. Check for renamed papers, workshop variants and errata. Prefer a formal publication, then an official program or acceptance, then an author preprint. Use the latest supported status in one row. A submission alone is insufficient to claim acceptance.
5. Inspect the paper or project link and the author repository tree. Distinguish implementation files from a README, a promise or third-party code. Keep papers without public implementations. Never infer that a missing link proves the authors released nothing.
6. Edit the CSV, regenerate the README and add a dated Chinese reading note with the changes. Check new links manually and verify the published branch after a non-forced update. If the remote changed, preserve those edits and repeat the checks. Keep unconfirmed candidates out of the index.

## Editing the catalog

The UTF-8 file [papers.csv](papers.csv) is the source for the tables. Use the existing track IDs. Choose a single primary track and one short reading cue. Store a canonical HTTPS source, a version-free arXiv ID when known and a resource label with its link. Leave both resource fields empty when an implementation is unverified.

- Publication states are `Published`, `Accepted`, `Program`, `Poster`, `Workshop` and `Preprint`.
- Resource labels are `Code`, `Library`, `Repository`, `Project`, `Announced` and `On request`. Only `Code` contributes to the implementation badge.
- Run `python3 scripts/catalog.py --date YYYY-MM-DD` with the actual update date, then `python3 scripts/catalog.py --check`. Review the diff. Edit only the prose outside the generated blocks in the README.
- The index is selective. A successful HTTP response cannot certify publication status, code authorship or reproducibility. Confirm timeouts, browser challenges and rate limits manually before changing any source.
