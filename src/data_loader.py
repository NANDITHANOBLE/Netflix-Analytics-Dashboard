import numpy as np
import pandas as pd
import streamlit as st

@st.cache_data
def load_and_clean_data():
    """
    Load and clean the Netflix dataset.

    Returns:
        pd.DataFrame: Cleaned Netflix dataset.
    """

    # Load CSV file.
    df = pd.read_csv("data/raw/netflix_titles.csv")

    # Remove duplicate records.
    df = df.drop_duplicates()

    # Fill missing values.
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["duration"] = df["duration"].fillna("Unknown")
    df["listed_in"] = df["listed_in"].fillna("Unknown")
    df["description"] = df["description"].fillna("No description available")

    # Convert date_added to datetime.
    df["date_added"] = pd.to_datetime(
        df["date_added"],
        format="%B %d, %Y",
        errors="coerce",
    )

    # Create date-related columns.
    df["date_added_year"] = df["date_added"].dt.year
    df["date_added_month"] = df["date_added"].dt.month

    # Extract numeric duration.
    # Example: "90 min" becomes 90, "2 Seasons" becomes 2.
    df["duration_number"] = pd.to_numeric(
        df["duration"].str.extract(r"(\d+)")[0],
        errors="coerce",
    )

    # Create separate duration fields using NumPy.
    df["movie_duration_minutes"] = np.where(
        df["type"] == "Movie",
        df["duration_number"],
        np.nan,
    )

    df["tv_show_seasons"] = np.where(
        df["type"] == "TV Show",
        df["duration_number"],
        np.nan,
    )

    return df