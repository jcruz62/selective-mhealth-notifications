"""
Off-policy evaluation and uncertainty (brief, section 6).

Placeholders only. Fill these in during build step 3.
"""


def notification_rate(decisions):
    """Share of eligible decision points where the policy sends. (Done: it is just the mean of 0/1.)"""
    return float(decisions.mean())


def ipw_policy_value(table, decisions):
    """
    Inverse-propensity-weighted estimate of mean 60-minute steps under a new policy.

    Idea: keep only rows where the logged action matches what the new policy would do,
    and weight each by 1 / propensity so they stand in for the rows that did not match.

        V_hat = mean over all rows of [ 1{action == decision} / propensity * steps_60min ]

    TODO: implement. Watch out for missing steps_60min values.
    """
    raise NotImplementedError("ipw_policy_value is still a TODO")


def cluster_bootstrap_ci(table, statistic_function, number_of_resamples=1000, random_seed=258):
    """
    95% confidence interval that resamples PARTICIPANTS (not rows),
    because decision points from the same person are correlated.

    TODO: implement in build step 3.
    """
    raise NotImplementedError("cluster_bootstrap_ci is still a TODO")
