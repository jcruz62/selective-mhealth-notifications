# Variable map: myBPmyLife `MRT Data.csv`

Checked against `myBPmyLife Data Dictionaries.xlsx` (sheet "MRT") and the data itself in `notebooks/01_data_audit.ipynb`.

**Role key:** ID = identifier · R = randomization · F = candidate feature (measured *before* the decision) · Y = outcome · X = do not use as a feature (measured after the decision, or post-randomization)

| Column | Role | Meaning (from dictionary) | Verified? | Notes |
|---|---|---|---|---|
| `ParticipantIdentifier` | ID | unique participant integer | ✅ | 294 in file; filter to the 287 in `coreCohortID.csv` to match the paper |
| `TimeEnrollment_to_PrefDate_days` | F | study day of the preference date | ✅ | range 8–180 among rolled rows (the study also restricts to 8–180) |
| `Phase` | — | participant's current phase | ✅ | active 193,068 · baseline 652 · preenrollment 3. Rows with a die roll are what matter |
| `TimeOfDay`, `TimeOfDayID` | F | Morning=1, Lunch=2, Afternoon=3, Evening=4 | ✅ | levels are **Morning / Lunch / Afternoon / Evening** (not "Midday"); ~47k rolls each |
| `DiceRollType` | R | `activity` or `diet` | ✅ | randomized ~50/50 (activity 0.500); missing for 4,482 rows with no roll |
| `IsDiceRollSuccess` | R | 1 = die said send | ✅ | 0.2501 (activity), 0.2473 (diet), so P(activity notification) = 0.125 overall |
| `NotificationType` | X | delivered message type (`activity` if ID contains "steps", `diet` if "salt") | ✅ | 549 successful activity rolls (2.3%) had no delivery, so use the roll (ITT) |
| `SumValues_Steps_30minBefore` | F | steps in 30 min before the roll | ✅ | 3.5% missing (same rows as missing outcome, mostly no watch) |
| `SumValues_WearTime_hr_30minBefore` | F | wear time in 30 min before | ✅ | |
| `IsPresent_HeartRate_30minBefore` | F | 1 if any heart rate detected in 30 min before | ✅ | 81.6% of rolls. **The study's availability indicator** (weight 0 when not available) |
| `NumValues_HeartRate_30minBefore` | F | count of heart-rate readings in 30 min before | ✅ | finer version of the above |
| `SumValues_Steps_60minAfter` | Y | **primary outcome**: steps in 60 min after roll | ✅ | 3.5% missing among rolled rows (5.8% over all rows); 15.8% zeros; median 230, max 9,225. Study uses log(steps + 0.5) |
| `SumValues_WearTime_hr_60minAfter` | X | wear time after roll | ✅ | missingness checks only |
| `SumValues_Steps_03hrAfter`, `_24hrAfter` | Y (secondary) | steps in 3 h / 24 h after | ✅ | sensitivity only; 24 h windows overlap the next decision points |
| `Overlaps_60min_json`, `Overlaps_24hr_json` | X | DiceRollRowIDs of other rolls within 60 min / 24 h | ✅ | only 0.5% of rolls have a 60-min overlap; drop them in a sensitivity analysis |
| `DoesPrefDateHaveRepeat`, `PrefRepeatRank` | — | participant changed preference time that day | ✅ | essentially never (0.003%) |
| `TimePref_to_DiceRoll_sec`, `TimeDiceRoll_to_Notification_sec` | X | timing of roll / delivery | ✅ | delivery timing is post-randomization |
| `NumValues_LowSaltChoices_*` | — | diet outcomes | ✅ | not used (diet arm) |

## Not in this file
Age, gender, race, community and baseline steps come from the separate myBPmyLife primary-study repo (`myBPmyLife_Analytic_5_10_2025.csv`) and `Baseline_Step_Counts.csv`. The study's main model adjusts for them, so baseline steps are worth merging in (that file *is* in `data/raw/MRT_myBPmyLife/`).
