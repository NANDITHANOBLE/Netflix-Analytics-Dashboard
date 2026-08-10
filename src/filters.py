import pandas as pd
import streamlit as st

def create_sidebar_filters(df: pd.DataFrame):
    """
    Create Streamlit sidebar filters.

    Returns:
        tuple: Selected type, country, genre, and year range.
    """

    st.sidebar.header("🎛️ Dashboard Filters")

    # Create individual country options.
    all_countries = (
        df["country"]
        .str.split(", ")
        .explode()
        .dropna()
        .unique()
    )

    all_countries = sorted(
        country for country in all_countries
        if country != "Unknown"
    )

    # Create individual genre options.
    all_genres = (
        df["listed_in"]
        .str.split(", ")
        .explode()
        .dropna()
        .unique()
    )

    all_genres = sorted(
        genre for genre in all_genres
        if genre != "Unknown"
    )

    # Get minimum and maximum release years.
    minimum_year = int(df["release_year"].min())
    maximum_year = int(df["release_year"].max())

    # Content type filter.
    selected_types = st.sidebar.multiselect(
        "Content Type",
        options=sorted(df["type"].unique()),
        default=sorted(df["type"].unique()),
    )

    # Country filter.
    selected_countries = st.sidebar.multiselect(
        "Country",
        options=all_countries,
        placeholder="All countries",
    )

    # Genre filter.
    selected_genres = st.sidebar.multiselect(
        "Genre",
        options=all_genres,
        placeholder="All genres",
    )

    # Release year range filter.
    selected_year_range = st.sidebar.slider(
        "Release Year Range",
        min_value=minimum_year,
        max_value=maximum_year,
        value=(minimum_year, maximum_year),
    )

    return (
        selected_types,
        selected_countries,
        selected_genres,
        selected_year_range,
    )

def apply_filters(
    df: pd.DataFrame,
    selected_types,
    selected_countries,
    selected_genres,
    selected_year_range,
):
    """
    Apply selected sidebar filters to the Netflix dataset.

    Returns:
        pd.DataFrame: Filtered Netflix dataset.
    """

    # Filter by release year first.
    filtered_df = df[
        df["release_year"].between(
            selected_year_range[0],
            selected_year_range[1],
        )
    ].copy()

    # Filter by Movie / TV Show.
    if selected_types:
        filtered_df = filtered_df[
            filtered_df["type"].isin(selected_types)
        ].copy()

    # Filter by country.
    if selected_countries:
        filtered_df = filtered_df[
            filtered_df["country"].apply(
                lambda country: any(
                    selected_country in country.split(", ")
                    for selected_country in selected_countries
                )
            )
        ].copy()

    # Filter by genre.
    if selected_genres:
        filtered_df = filtered_df[
            filtered_df["listed_in"].apply(
                lambda genres: any(
                    selected_genre in genres.split(", ")
                    for selected_genre in selected_genres
                )
            )
        ].copy()

    return filtered_df