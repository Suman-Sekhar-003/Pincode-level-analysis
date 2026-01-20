import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# -------- SMALL PIE + BAR --------

def plot_age_pie_bar(enroll_df):
    labels = ["0-5", "5-17", "18+"]
    values = [
        enroll_df["age_0_5"].sum(),
        enroll_df["age_5_17"].sum(),
        enroll_df["age_18_greater"].sum(),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(6, 3))

    # Pie Chart
    axes[0].pie(values, labels=labels, autopct="%1.1f%%")
    axes[0].set_title("Enrollment Share by Age")

    # Bar Chart
    sns.barplot(x=labels, y=values, ax=axes[1])
    axes[1].set_title("Age-wise Enrollment")
    axes[1].set_ylabel("Count")

    plt.tight_layout()
    return fig


def plot_monthly_trend(trend_df, title, y_label):
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot(trend_df["month"], trend_df.iloc[:, 1], marker="o")
    ax.set_title(title)
    ax.set_xlabel("Month")
    ax.set_ylabel(y_label)
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig


def plot_child_trend(trend_df):
    return plot_monthly_trend(
        trend_df,
        "Month-wise Child Enrollment Trend",
        "Child Enrollments"
    )


def plot_demo_trend(trend_df):
    return plot_monthly_trend(
        trend_df,
        "Month-wise Demographic Trend",
        "Total Population"
    )


def plot_bio_trend(trend_df):
    return plot_monthly_trend(
        trend_df,
        "Month-wise Biometric Updates Trend",
        "Biometric Updates"
    )
