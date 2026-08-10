import pandas as pd

def get_overview_metrics(df: pd.DataFrame):
    """
    Calculate KPI values for dashboard cards.
    """

    total_titles = len(df)

    movies = len(
        df[df["type"] == "Movie"]
    )

    tv_shows = len(
        df[df["type"] == "TV Show"]
    )

    all_genres = (
        df["listed_in"]
        .str.split(", ")
        .explode()
    )

    unique_genres = all_genres[
        all_genres != "Unknown"
    ].nunique()

    all_countries = (
        df["country"]
        .str.split(", ")
        .explode()
    )

    unique_countries = all_countries[
        all_countries != "Unknown"
    ].nunique()

    return {
        "total_titles": total_titles,
        "movies": movies,
        "tv_shows": tv_shows,
        "unique_genres": unique_genres,
        "unique_countries": unique_countries,
        "oldest_year": int(df["release_year"].min()),
        "latest_year": int(df["release_year"].max()),
    }

def get_content_type_counts(df: pd.DataFrame):
    """Return Movie and TV Show counts."""

    result = df["type"].value_counts().reset_index()
    result.columns = ["Type", "Count"]

    return result

def get_rating_counts(df: pd.DataFrame):
    """Return top 10 maturity ratings."""

    result = (
        df["rating"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    result.columns = ["Rating", "Count"]

    return result

def get_top_genres(df: pd.DataFrame):
    """Return top 10 genres."""

    genres = (
        df["listed_in"]
        .str.split(", ")
        .explode()
    )

    result = (
        genres[genres != "Unknown"]
        .value_counts()
        .head(10)
        .sort_values()
        .reset_index()
    )

    result.columns = ["Genre", "Count"]

    return result

def get_top_countries(df: pd.DataFrame):
    """Return top 10 content-producing countries."""

    countries = (
        df["country"]
        .str.split(", ")
        .explode()
    )

    result = (
        countries[countries != "Unknown"]
        .value_counts()
        .head(10)
        .sort_values()
        .reset_index()
    )

    result.columns = ["Country", "Count"]

    return result

def get_world_map_data(df: pd.DataFrame):
    """Return all country counts for the choropleth map."""

    countries = (
        df["country"]
        .str.split(", ")
        .explode()
    )

    result = (
        countries[countries != "Unknown"]
        .value_counts()
        .reset_index()
    )

    result.columns = ["Country", "Count"]

    return result

def get_year_growth(df: pd.DataFrame):
    """Return yearly Movie and TV Show counts."""

    return (
        df.groupby(["release_year", "type"])
        .size()
        .reset_index(name="Count")
    )

def get_top_directors(df: pd.DataFrame):
    """Return top 10 directors."""

    directors = (
        df["director"]
        .str.split(", ")
        .explode()
    )

    result = (
        directors[
            (directors != "Unknown")
            & (directors.notna())
        ]
        .value_counts()
        .head(10)
        .sort_values()
        .reset_index()
    )

    result.columns = ["Director", "Count"]

    return result

def get_top_actors(df: pd.DataFrame):
    """Return top 10 actors / cast members."""

    actors = (
        df["cast"]
        .str.split(", ")
        .explode()
    )

    result = (
        actors[
            (actors != "Unknown")
            & (actors.notna())
        ]
        .value_counts()
        .head(10)
        .sort_values()
        .reset_index()
    )

    result.columns = ["Actor", "Count"]

    return result