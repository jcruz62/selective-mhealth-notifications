"""
Train / test split BY PARTICIPANT (brief, section 6: "Generalization").

A person must never appear in both training and test data, otherwise the model
can memorize that person's habits and look better than it really is on new people.
"""

import numpy as np


def split_by_participant(table, test_fraction=0.2, random_seed=258):
    """
    Return (train_table, test_table) where the two share no participant.

    test_fraction : share of PEOPLE (not rows) held out for testing
    random_seed   : fixed so everyone gets the same split every time
    """
    # np.unique gives each participant ID once, sorted.
    participant_ids = np.unique(table["participant_id"])

    random_generator = np.random.default_rng(seed=random_seed)
    shuffled_ids = random_generator.permutation(participant_ids)

    number_of_test_people = int(round(test_fraction * len(shuffled_ids)))
    test_ids = set(shuffled_ids[:number_of_test_people])

    # .isin() checks, row by row, whether the participant is in test_ids.
    is_test_row = table["participant_id"].isin(test_ids)
    train_table = table.loc[~is_test_row].reset_index(drop=True)   # ~ means "not"
    test_table = table.loc[is_test_row].reset_index(drop=True)
    return train_table, test_table
