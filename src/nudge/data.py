"""
Loading and shaping the myBPmyLife micro-randomized trial data.

One row of "MRT Data.csv" = one participant x one decision point.
At each decision point the app "rolled a die":
    - DiceRollType      : which kind of notification was eligible ("activity" or "diet")
    - IsDiceRollSuccess : 1 if the roll said "send", 0 if it said "stay silent"

VERIFIED in 01_data_audit.ipynb:
    - Die type is randomized about 50/50 (activity 0.500), then P(send) = 0.25
      within each type (activity 0.2501). So P(activity notification) = 0.125
      over all rolled decision points.
    - Within activity-type rolls, send vs silent is a clean randomized
      comparison with propensity 0.25, which is what build_activity_table uses.
    - 287 of the 294 participants form the study's core cohort (coreCohortID.csv).
    - The study treats a decision point as "available" when heart rate was
      detected in the 30 minutes before the roll; the outcome is almost never
      missing when available.
"""

import pandas as pd

from nudge.paths import MYBPMYLIFE_DIR, MYBPMYLIFE_REPO_DIR


# Columns measured BEFORE the decision -> allowed as model features.
PRE_DECISION_FEATURES = [
    "TimeOfDay",                            # Morning / Lunch / Afternoon / Evening (verified)
    "TimeEnrollment_to_PrefDate_days",      # study day
    "SumValues_Steps_30minBefore",          # recent activity
    "SumValues_WearTime_hr_30minBefore",    # was the watch being worn?
    "IsPresent_HeartRate_30minBefore",      # any heart-rate signal recently?
]

# The proximal outcome from the trial.
OUTCOME = "SumValues_Steps_60minAfter"


def load_mrt_data():
    """Read the main decision-point file into a pandas DataFrame."""
    file_path = MYBPMYLIFE_DIR / "MRT Data.csv"
    # low_memory=False makes pandas read the whole file before guessing column types,
    # which avoids "mixed type" warnings on large files.
    table = pd.read_csv(filepath_or_buffer=file_path, low_memory=False)
    return table


def load_moderator_data():
    """Read the moderator file (same rows, plus extra columns like SodiumIntakeScore, app searches)."""
    file_path = MYBPMYLIFE_DIR / "Moderator.csv"
    table = pd.read_csv(filepath_or_buffer=file_path, low_memory=False)
    return table


def load_core_cohort_ids():
    """Return the set of the 287 participant IDs the study team analyzed."""
    file_path = MYBPMYLIFE_REPO_DIR / "coreCohortID.csv"
    cohort_table = pd.read_csv(filepath_or_buffer=file_path)
    return set(cohort_table["ParticipantIdentifier"])


def build_activity_table(mrt_table, assumed_send_probability=0.25,
                         restrict_to_core_cohort=True, available_only=False):
    """
    Keep only activity-type decision points and add the columns the policy code expects.

    restrict_to_core_cohort : keep only the 287 analyzed participants (matches the paper)
    available_only          : keep only rows with heart rate in the 30 min before
                              (the study's availability definition)

    Returns a DataFrame with:
        participant_id, the PRE_DECISION_FEATURES, action (1 = send, 0 = silent),
        propensity (probability of the action that actually happened), steps_60min (outcome)
    """
    # Boolean mask: True for rows where the die was rolled for an activity message.
    is_activity_roll = mrt_table["DiceRollType"] == "activity"
    activity_rows = mrt_table.loc[is_activity_roll].copy()

    if restrict_to_core_cohort:
        core_ids = load_core_cohort_ids()
        is_core = activity_rows["ParticipantIdentifier"].isin(core_ids)
        activity_rows = activity_rows.loc[is_core]

    if available_only:
        is_available = activity_rows["IsPresent_HeartRate_30minBefore"] == 1
        activity_rows = activity_rows.loc[is_available]

    # Rename to short, readable names.
    activity_rows["participant_id"] = activity_rows["ParticipantIdentifier"]
    activity_rows["action"] = activity_rows["IsDiceRollSuccess"].astype(int)
    activity_rows["steps_60min"] = activity_rows[OUTCOME]

    # Propensity = probability of the action that was actually taken.
    # If action == 1 it is p; if action == 0 it is (1 - p).
    sent = activity_rows["action"] == 1
    activity_rows["propensity"] = 1.0 - assumed_send_probability
    activity_rows.loc[sent, "propensity"] = assumed_send_probability

    keep_columns = ["participant_id"] + PRE_DECISION_FEATURES + ["action", "propensity", "steps_60min"]
    return activity_rows[keep_columns].reset_index(drop=True)
