# Data

Nothing in `raw/` or `processed/` is committed. Recreate it with:

```bash
python scripts/download_data.py
```

After running, you will have:

| Path | What it is |
|---|---|
| `raw/myBPmyLife/MRT Data.csv` | One row per participant × decision point: die roll, notification sent, steps before/after |
| `raw/myBPmyLife/Moderator.csv` | Same rows plus extra columns (SodiumIntakeScore, app searches, device data points) |
| `raw/MRT_myBPmyLife/myBPmyLife Data Dictionaries.xlsx` | Official column definitions; read this first |
| `raw/MRT_myBPmyLife/*.Rmd` | The study team's R analysis code (useful for replication, build step 2) |
| `raw/MRT_myBPmyLife/coreCohortID.csv` | Likely the analyzed cohort (verify) |
| `raw/HeartStepsV1/data_files/` | Backup dataset (CC BY 4.0) |

The myBPmyLife repository has no license file, so cite it and don't redistribute the data.
