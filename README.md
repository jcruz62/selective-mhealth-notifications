# The Cost of a Nudge

**Learning when an activity notification is worth sending.** CSE 258R course project (Assignment 2).

Can a machine-learning notification policy send **fewer** walking reminders while keeping their estimated benefit on short-term physical activity? The "recommendation" here is an action, *send* or *stay silent*. We learn it from a micro-randomized trial, where the reminders were randomized, so the logged send probabilities let us evaluate new policies off-policy.

## Research questions

| | Question |
|---|---|
| **Primary** | Can an uncertainty-aware policy cut the notification rate while preserving estimated 60-minute step outcomes vs practical baselines? |
| **Generalization** | Does it hold on entirely held-out participants? |
| **Exploratory** | Which pre-notification contexts go with larger or more uncertain estimated benefit? |
| **Sensitivity** | How much do conclusions move with missing steps, feature choice, and policy assumptions? |

A null result (no policy beats a simple rule) is a valid, reportable outcome.

## Data

| | myBPmyLife (primary) | HeartSteps V1 (backup) |
|---|---|---|
| Source | [WIRED-L-um/MRT_myBPmyLife](https://github.com/WIRED-L-um/MRT_myBPmyLife) | [klasnja/HeartStepsV1](https://github.com/klasnja/HeartStepsV1) |
| Participants | 294 in file (287 analyzed in paper) | 37 |
| Decision points | 193,723 | up to 5/day for 6 weeks |
| Outcome | steps in 60 min after decision | steps in 30 min after decision |

Data is **not committed**. Download it with the script below; see [`data/README.md`](data/README.md).

## Setup

```bash
# 1. Clone and enter the repo
git clone https://github.com/jcruz62/selective-mhealth-notifications.git
cd selective-mhealth-notifications

# 2a. Conda (recommended)
conda env create --file environment.yml
conda activate nudge

# 2b. ...or a plain virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                   # makes `from nudge import ...` work in notebooks

# 3. Download the data (about 100 MB)
python scripts/download_data.py

# 4. Open the notebooks
jupyter lab
```

## Repo layout

```
selective-mhealth-notifications/
├── data/
│   ├── raw/              # downloaded datasets (git-ignored)
│   └── processed/        # cleaned tables you create (git-ignored)
├── docs/
│   └── variable_map.md   # what each column means; fill in during the audit
├── notebooks/
│   └── 01_data_audit.ipynb
├── reports/figures/      # saved plots for the write-up and video
├── scripts/
│   └── download_data.py
├── src/nudge/            # shared code, imported by notebooks
│   ├── paths.py          # every file path in one place
│   ├── data.py           # load CSVs, build the activity-vs-silent table
│   ├── split.py          # train/test split by participant
│   ├── policies.py       # never-send (done), time-of-day rule, uncertainty-aware (TODO)
│   └── evaluation.py     # notification rate (done), IPW value, cluster bootstrap (TODO)
├── environment.yml
├── requirements.txt
└── pyproject.toml
```

## Build plan

- [x] **1. Data audit.** Run `01_data_audit.ipynb`, fill in `docs/variable_map.md`, confirm myBPmyLife vs HeartSteps.
- [ ] **2. Replicate a published fact.** Reproduce the paper's average effect of activity notifications on steps.
- [ ] **3. Simple baselines.** Time-of-day rule plus a regularized outcome model; IPW evaluation on held-out participants.
- [ ] **4. Cautious policy.** Estimate benefit and uncertainty; tune k and λ on training data only; compare at matched notification budgets.
- [ ] **5. Write-up.** Figures, confidence intervals, null and sensitivity results; export the notebook to HTML.

## Assignment 2 deliverables

- Documented Jupyter notebook exported to HTML (task, EDA, modeling, evaluation, related work)
- ~20-minute presentation video (link)
- Peer-grading report

## Key references

1. Golbus et al. (2026). *Impact of Push Notifications on Physical Activity and Sodium Intake Among Patients With Hypertension.* JMIR 28:e78218.
2. Klasnja et al. (2019). *Efficacy of Contextually Tailored Suggestions for Physical Activity: A Micro-randomized Optimization Trial of HeartSteps.* Ann Behav Med 53(6).
3. Liao et al. (2020). *Personalized HeartSteps: A Reinforcement Learning Algorithm for Optimizing Physical Activity.* IMWUT.
