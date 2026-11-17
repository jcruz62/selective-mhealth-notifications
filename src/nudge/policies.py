"""
Notification policies (brief, section 5).

Every policy is a function that takes a table of decision points and returns
a pandas Series of 0/1: 1 = "send an activity notification", 0 = "stay silent".
"""

import pandas as pd


def never_send(table):
    """Lower-burden reference: never notify. (Worked example of the policy format.)"""
    decisions = pd.Series(data=0, index=table.index)
    return decisions


def time_of_day_rule(table, send_times):
    """
    Simple contextual baseline: send only at certain times of day.

    send_times : list of TimeOfDay labels to send at, e.g. ["Afternoon"]
    TODO: implement. Hint: table["TimeOfDay"].isin(...) gives True/False per row;
          convert to 0/1 with .astype(int).
    """
    raise NotImplementedError("time_of_day_rule is still a TODO")


def uncertainty_aware_policy(estimated_benefit, uncertainty, caution_k, threshold_lambda):
    """
    Proposed method: send if  benefit - k * uncertainty > lambda.

    TODO: implement after the outcome model exists (brief, section 4).
    """
    raise NotImplementedError("uncertainty_aware_policy is still a TODO")
