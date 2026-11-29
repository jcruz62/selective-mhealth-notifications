# The Cost of a Nudge

CSE 258R Assignment 2 · Jade Cruz, Haoyang Huang, Yiyi Zhu · UC San Diego, November 2026

Can a targeted notification policy keep most of the benefit with half the notifications?

Each evening at 8 PM, an app either sends a notification or stays silent. We treat that as a recommendation problem with a budget: pick which person-days get a notification so that people still open the app as often as possible. The outcome is whether the person opens the app between 8 and 9 PM.

## Data

The Drink Less micro-randomized trial (Bell et al., JMIR mHealth uHealth 2023): 349 new users, 30 days each, 10,470 person-days. On each day, a notification was sent at random with probability 0.6.

The data is public on OSF: https://osf.io/w3szp. Download `FINAL Dataset_A.rds` from the Data folder and put it in the same folder as the notebook. The data file is not included in this repo.

## Files

| File | What it is |
|---|---|
| `cost_of_a_nudge_workbook.ipynb` | The full analysis: data and features, replication, exploratory analysis, course baselines, policy learning, held-out evaluation, primary test, sensitivity analyses, feature ablation, figures |
| `cost_of_a_nudge_workbook.html` | The same notebook, already run, with all outputs |
| `requirements.txt` | Python packages |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook cost_of_a_nudge_workbook.ipynb
```

Then run all cells. The full-pipeline bootstraps take a while (the logistic model's 1,000 replicates take about 3 minutes on 2 cores, and the sensitivity and ablation runs add more). Every random step has a fixed seed.

## Main results

All results are on people the model never saw (5-fold cross-fitting by person), with doubly robust policy values and 95% intervals from a full-pipeline participant bootstrap.

- The notification works on average: risk ratio 3.48 (95% CI 2.82 to 4.26), matching the paper's 3.52.
- At a 50% send rate, the learned policy keeps 91% of the gain from always sending (82% to 93%). The primary test (keep at least 80%) passes, with a margin of +0.96 points (0.13 to 1.24).
- It beats a random policy at the same send rate by 3.7 points (2.5 to 4.2).
- Boosted trees predict better than logistic regression but do not decide better (88% kept, fails the test).
- Running history and study day carry the policy. Dropping either one pushes it down to the 80% bar.

## Limitations

The outcome is app opens, not drinking. It is one trial over one month. Fewer notifications does not show that people felt less bothered. The 80% bar was set after looking at raw splits, but before any policy was scored. Policies are scored on logged data, not deployed.
