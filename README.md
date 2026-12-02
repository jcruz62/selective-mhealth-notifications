# The Cost of a Nudge: Can a Targeted Notification Policy Keep Most of the Benefit?

Jade Cruz, Haoyang Huang, Yiyi Zhu

CSE 258R Assignment 2, University of California San Diego, December 2026

## Key Points

Question: Can a mobile health app send notifications on only half of days and still keep most of the benefit of sending every day?

Findings: In a secondary analysis of a micro-randomized trial with 349 people and 10,470 person-days, a learned send policy at a 50% budget kept 90.6% (95% CI 81.6% to 93.0%) of the always-send gain on people the model never saw, which passed the prespecified bar of 80%.

Meaning: The benefit of a notification is concentrated on predictable days, so an app can send far fewer notifications without losing much of the benefit.

## Abstract

Importance: Apps often send a notification every day, but each one takes some of the user's attention, and too many can lead people to turn them off. If the benefit of a notification is not the same on every day, a policy could send fewer and keep most of the benefit.

Objective: To find out whether a learned notification policy at a 50% budget keeps at least 80% of the benefit of sending every day, judged on people the model never saw.

Design, Setting, and Participants: Secondary analysis of the Drink Less micro-randomized trial, a UK app for cutting back on drinking. New users were randomized every evening at 8 PM for their first 30 days (349 people, 10,470 person-days). People were split into 5 groups, and each group was scored by a model trained on the other 4.

Exposures: A notification at 8 PM, sent at random with probability 0.6 (0.3 standard message, 0.3 new message) or not sent (0.4).

Main Outcomes and Measures: The outcome was opening the app between 8 and 9 PM. The benefit of sending was estimated with a logistic regression with sent by context interaction terms (an S-learner), and policies were scored with doubly robust off-policy evaluation. The primary measure was the margin, the model's gain minus 80% of the always-send gain, with 95% CIs from a bootstrap that resampled whole people and reran the full pipeline 1,000 times.

Results: A notification raised the open rate from 3.6% to 12.6% (risk ratio 3.48, 95% CI 2.82 to 4.26), basically the same as the paper's 3.52. The effect was larger for people who had used the app recently (about 23 vs 8 percentage points) and shrank over the study. At a 50% budget, the policy kept 90.6% (95% CI 81.6% to 93.0%) of the always-send gain, and the margin was 0.96 points (95% CI 0.13 to 1.24), so the test passed. It also beat a random policy at the same send rate by 3.7 points (95% CI 2.5 to 4.2). Boosted trees were the best predictor (AUC 0.837 vs 0.828) but did not pass (88.2% kept). Removing study day or running history pushed the policy down to the 80% bar.

Conclusions and Relevance: In this trial, sending on half the days kept about 91% of the benefit. Also good to note that the model that predicted best was not the one that decided best, so recommender systems should be judged on their decisions and not only their predictions. The policy was scored on logged data, so a trial that actually uses it would be the next step.

## Files

| File | What it is |
|---|---|
| cost_of_a_nudge_workbook.ipynb | The full analysis: data and features, audit and replication, exploratory analysis, course baselines, policy learning and held-out evaluation, primary test, sensitivity, feature removal, figures, related work |
| cost_of_a_nudge_workbook.html | The same notebook, already run, with all outputs |
| video_url.txt | Link to the presentation video |
| requirements.txt | Python packages |

## Data

The data is public on the Open Science Framework (osf.io/w3szp). Download FINAL Dataset_A.rds from the Data folder and put it in the same folder as the notebook. The data file is not included in this repo.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook cost_of_a_nudge_workbook.ipynb
```

Then run all cells. Every random step uses a fixed seed, so the numbers come out the same each time. A full run takes about 45 minutes, mostly from the bootstraps and the feature removal runs.

## Limitations

The outcome is opening the app, not actually drinking less. This is one trial over 30 days. Fewer notifications does not show that people felt less bothered. The 80% bar and 50% budget were picked after looking at the raw splits, but before any policy was scored. All policies are scored on logged data, not a real deployment.

## References

1. Bell L, Garnett C, Bao Y, et al. How notifications affect engagement with a behavior change app: results from a micro-randomized trial. JMIR Mhealth Uhealth. 2023;11:e38342.
2. Drink Less micro-randomized trial data. Open Science Framework. Accessed November 2026. https://osf.io/w3szp
3. Liao P, Greenewald K, Klasnja P, Murphy S. Personalized HeartSteps: a reinforcement learning algorithm for optimizing physical activity. Proc ACM Interact Mob Wearable Ubiquitous Technol. 2020;4(1):18.
4. Saengkyongam S, Pfister N, Klasnja P, Murphy S, Peters J. Effect-invariant mechanisms for policy generalization. J Mach Learn Res. 2024;25.
5. Künzel SR, Sekhon JS, Bickel PJ, Yu B. Metalearners for estimating heterogeneous treatment effects using machine learning. Proc Natl Acad Sci U S A. 2019;116(10):4156-4165.
6. Dudík M, Langford J, Li L. Doubly robust policy evaluation and learning. In: Proceedings of the 28th International Conference on Machine Learning. 2011:1097-1104.
