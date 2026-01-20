import pandas as pd

def filter_by_location(df, state, district, pincode):
    return df[
        (df["state"] == state) &
        (df["district"] == district) &
        (df["pincode"] == pincode)
    ].copy()


def compute_basic_metrics(enroll_df, demo_df, bio_df):
    total_enrollment = (
        enroll_df["age_0_5"].sum()
        + enroll_df["age_5_17"].sum()
        + enroll_df["age_18_greater"].sum()
    )

    total_demographic = (
        demo_df["demo_age_5_17"].sum()
        + demo_df["demo_age_17_"].sum()
    )

    total_biometric = (
        bio_df["bio_age_5_17"].sum()
        + bio_df["bio_age_17_"].sum()
    )

    coverage_gap = max(total_demographic - total_enrollment, 0)

    gap_percent = (
        (coverage_gap / total_demographic) * 100
        if total_demographic > 0 else 0
    )

    quality_ratio = (
        total_biometric / total_enrollment
        if total_enrollment > 0 else 0
    )

    return {
        "total_enrollment": int(total_enrollment),
        "total_demographic": int(total_demographic),
        "total_biometric": int(total_biometric),
        "coverage_gap": int(coverage_gap),
        "gap_percent": round(gap_percent, 2),
        "quality_ratio": round(quality_ratio, 3),
    }


def to_monthly(df, value_col):
    df = df.copy()
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return (
        df.groupby("month")[value_col]
        .sum()
        .reset_index()
        .sort_values("month")
    )


def compute_child_trend(enroll_df):
    df = enroll_df.copy()
    df["child_enrollment"] = df["age_0_5"] + df["age_5_17"]
    trend = to_monthly(df, "child_enrollment")

    status = "insufficient_data"
    if len(trend) >= 2:
        if trend.iloc[-1, 1] > trend.iloc[0, 1]:
            status = "increasing"
        elif trend.iloc[-1, 1] < trend.iloc[0, 1]:
            status = "decreasing"
        else:
            status = "stable"

    return trend, status


def compute_demographic_trend(demo_df):
    df = demo_df.copy()
    df["total_demo"] = df["demo_age_5_17"] + df["demo_age_17_"]
    trend = to_monthly(df, "total_demo")

    status = "insufficient_data"
    if len(trend) >= 2:
        if trend.iloc[-1, 1] > trend.iloc[0, 1]:
            status = "increasing"
        elif trend.iloc[-1, 1] < trend.iloc[0, 1]:
            status = "decreasing"
        else:
            status = "stable"

    return trend, status


def compute_biometric_trend(bio_df):
    df = bio_df.copy()
    df["total_bio"] = df["bio_age_5_17"] + df["bio_age_17_"]
    trend = to_monthly(df, "total_bio")

    status = "insufficient_data"
    if len(trend) >= 2:
        if trend.iloc[-1, 1] > trend.iloc[0, 1]:
            status = "increasing"
        elif trend.iloc[-1, 1] < trend.iloc[0, 1]:
            status = "decreasing"
        else:
            status = "stable"

    return trend, status
