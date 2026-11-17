# Variable map: myBPmyLife `MRT Data.csv`

The brief's "next practical step". Confirm each row against `myBPmyLife Data Dictionaries.xlsx`, then fill in **Verified?** and **Notes**.

**Role key:** ID = identifier · R = randomization · F = candidate feature (measured *before* the decision) · Y = outcome · X = do not use as a feature (measured after the decision)

| Column | Role | Our working meaning | Verified? | Notes |
|---|---|---|---|---|
| `ParticipantIdentifier` | ID | participant | | 294 in file vs 287 in paper |
| `TimeEnrollment_to_PrefDate_days` | F | study day | | |
| `Phase` | — | baseline / active / preenrollment | | keep `active` only? |
| `TimeOfDay`, `TimeOfDayID` | F | which of the 4 daily decision points | | |
| `DiceRollType` | R | activity or diet die | | ~50/50? random or scheduled? |
| `IsDiceRollSuccess` | R | 1 = die said send | | ≈25% within each type |
| `NotificationType` | X | what was actually delivered | | a few successful rolls have no delivery |
| `SumValues_Steps_30minBefore` | F | recent activity | | |
| `SumValues_WearTime_hr_30minBefore` | F | watch worn recently | | |
| `IsPresent_HeartRate_30minBefore` | F | any heart-rate data recently | | |
| `SumValues_Steps_60minAfter` | Y | **primary outcome** | | 5.8% missing; right-skewed |
| `SumValues_WearTime_hr_60minAfter` | X | wear time after decision | | useful for missingness checks only |
| `SumValues_Steps_03hrAfter`, `_24hrAfter` | Y (secondary) | longer windows | | sensitivity only |
| `Overlaps_60min_json`, `Overlaps_24hr_json` | ? | overlapping decision windows | | could bias outcome; check |
