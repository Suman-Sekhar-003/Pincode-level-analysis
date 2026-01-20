import pandas as pd
import streamlit as st
import hashlib

# ---- Helper to force cache refresh if files change ----
def _file_hash(path):
    """Create a hash of file so Streamlit cache invalidates if file changes."""
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

@st.cache_data(show_spinner=False)
def load_data(_enroll_hash, _demo_hash, _bio_hash):
    """
    Streamlit will reload this function whenever any file hash changes,
    so cleaned datasets are always reflected in the app.
    """

    enroll_df = pd.read_csv("data/Enroll_Clean.csv")
    demo_df = pd.read_csv("data/Demo_Clean.csv")
    bio_df = pd.read_csv("data/Bio_Clean.csv")

    # Convert YYYYMMDD to datetime
    for df in [enroll_df, demo_df, bio_df]:
        df["date"] = pd.to_datetime(df["date"], format="%Y%m%d", errors="coerce")

    # ---------- 🔹 CRITICAL CLEANING STEP (YOUR FIX) ----------
    for df in [enroll_df, demo_df, bio_df]:
        # Standardize text properly
        df["state"] = (
            df["state"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

        df["district"] = (
            df["district"]
            .astype(str)
            .str.strip()
            .str.lower()
            .str.replace(r"\s+", " ", regex=True)   # remove extra spaces
        )

    return enroll_df, demo_df, bio_df


def get_states(enroll_df):
    return sorted(enroll_df["state"].dropna().unique().tolist())


def get_districts(enroll_df, state):
    df = enroll_df[enroll_df["state"] == state]
    districts = (
        df["district"]
        .dropna()
        .unique()
        .tolist()
    )
    return sorted(districts)


def get_pincodes(enroll_df, state, district):
    df = enroll_df[
        (enroll_df["state"] == state) &
        (enroll_df["district"] == district)
    ]

    pincodes = (
        df["pincode"]
        .dropna()
        .unique()
        .tolist()
    )
    return sorted(pincodes)
