from datetime import date, timedelta
import pandas as pd

CALORIES_PER_REP = {
    "Squats": 0.32,
    "Push-ups": 0.29,
    "Biceps Curls (Dumbbell)": 0.14,
    "Shoulder Press": 0.20,
    "Lunges": 0.30,
}
DEFAULT_CALORIES_PER_REP = 0.22


def build_history_dataframe(history_rows) -> pd.DataFrame:
    if not history_rows:
        return pd.DataFrame(
            columns=["Exercise", "Reps", "Sets", "Time (sec)", "Date", "Est. Calories"]
        )

    records = [
        {
            "Exercise": row["exercise_name"],
            "Reps": int(row["reps"] or 0),
            "Sets": int(row["sets"] or 0),
            "Time (sec)": int(round(row["time"] or 0)),
            "Date": row["created_at"],
        }
        for row in history_rows
    ]

    df = pd.DataFrame(records)
    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df["Est. Calories"] = df.apply(
        lambda r: round(
            r["Reps"] * CALORIES_PER_REP.get(r["Exercise"], DEFAULT_CALORIES_PER_REP),
            1,
        ),
        axis=1,
    )
    return df


def compute_active_streak(dates) -> int:
    unique_dates = set(dates)
    if not unique_dates:
        return 0

    today = date.today()
    if today in unique_dates:
        current = today
    elif (today - timedelta(days=1)) in unique_dates:
        current = today - timedelta(days=1)
    else:
        return 0

    streak = 0
    while current in unique_dates:
        streak += 1
        current -= timedelta(days=1)
    return streak


def compute_kpis(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "total_reps": 0,
            "total_sets": 0,
            "est_calories": 0.0,
            "active_streak": 0,
        }

    return {
        "total_reps": int(df["Reps"].sum()),
        "total_sets": int(df["Sets"].sum()),
        "est_calories": round(float(df["Est. Calories"].sum()), 1),
        "active_streak": compute_active_streak(df["Date"].tolist()),
    }


def reps_by_exercise(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["Exercise", "Reps"])
    return (
        df.groupby("Exercise", as_index=False)["Reps"]
        .sum()
        .sort_values("Reps", ascending=False)
        .set_index("Exercise")
    )


def daily_reps_trend(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["Date", "Reps"])
    return (
        df.groupby("Date", as_index=False)["Reps"]
        .sum()
        .sort_values("Date")
        .set_index("Date")
    )


def aggregate_history(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    agg_df = (
        df.groupby(["Exercise", "Date"], as_index=False)
        .agg(
            {
                "Reps": "sum",
                "Sets": "sum",
                "Time (sec)": "sum",
                "Est. Calories": "sum",
            }
        )
        .sort_values(["Date", "Exercise"], ascending=[False, True])
        .reset_index(drop=True)
    )
    agg_df["Est. Calories"] = agg_df["Est. Calories"].round(1)
    agg_df.index += 1
    return agg_df


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8")
