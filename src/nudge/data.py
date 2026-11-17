"""
Loading and shaping the myBPmyLife micro-randomized trial data.

One row of "MRT Data.csv" = one participant x one decision point.
At each decision point the app "rolled a die":
    - DiceRollType      : which kind of notification was eligible ("activity" or "diet")
    - IsDiceRollSuccess : 1 if the roll said "send", 0 if it said "stay silent"

ASSUMPTION TO VERIFY in the data audit (brief, section 9 step 1):
    Within activity-type rolls, P(send) = 0.25. If that holds, activity-roll rows
    form a clean randomized comparison of "activity notification" vs "silent",
    and the diet arm can be set aside for the main analysis.
"""

import pandas as pd

from nudge.paths import MYBPMYLIFE_DIR


# Columns measured BEFORE the decision -> allowed as model features.
PRE_DECISION_FEATURES = [
    "TimeOfDay",                            # Morning / Midday / Afternoon / Evening (check levels)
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


def build_activity_table(mrt_table, assumed_send_probability=0.25):
    """
    Keep only activity-type decision points and add the columns the policy code expects.

    Returns a DataFrame with:
        participant_id, the PRE_DECISION_FEATURES, action (1 = send, 0 = silent),
        propensity (probability of the action that actually happened), steps_60min (outcome)
    """
    # Boolean mask: True for rows where the die was rolled for an activity message.
    is_activity_roll = mrt_table["DiceRollType"] == "activity"
    activity_rows = mrt_table.loc[is_activity_roll].copy()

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
