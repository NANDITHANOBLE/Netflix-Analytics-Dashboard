import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns

NETFLIX_RED = "#E50914"
MOVIE_COLOR = "#E50914"
TV_SHOW_COLOR = "#46D369"

def create_content_type_chart(content_counts):
    """Create Movies vs TV Shows donut chart."""

    figure = px.pie(
        content_counts,
        names="Type",
        values="Count",
        hole=0.50,
        color="Type",
        color_discrete_map={
            "Movie": MOVIE_COLOR,
            "TV Show": TV_SHOW_COLOR,
        },
        title="Movies vs TV Shows",
    )

    return figure

def create_rating_chart(rating_counts):
    """Create ratings distribution chart."""

    figure = px.bar(
        rating_counts,
        x="Rating",
        y="Count",
        color="Count",
        text="Count",
        color_continuous_scale="Reds",
        title="Top 10 Ratings Distribution",
    )

    figure.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Rating",
        yaxis_title="Number of Titles",
    )

    return figure

def create_genre_chart(genre_counts):
    """Create top genres horizontal bar chart."""

    figure = px.bar(
        genre_counts,
        x="Count",
        y="Genre",
        orientation="h",
        color="Count",
        text="Count",
        color_continuous_scale="Reds",
        title="Top 10 Netflix Genres",
    )

    figure.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Number of Titles",
        yaxis_title="Genre",
    )

    return figure

def create_country_chart(country_counts):
    """Create top country horizontal bar chart."""

    figure = px.bar(
        country_counts,
        x="Count",
        y="Country",
        orientation="h",
        color="Count",
        text="Count",
        color_continuous_scale="Reds",
        title="Top 10 Content-Producing Countries",
    )

    figure.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Number of Titles",
        yaxis_title="Country",
    )

    return figure

def create_year_growth_chart(year_growth):
    """Create yearly content growth line chart."""

    figure = px.line(
        year_growth,
        x="release_year",
        y="Count",
        color="type",
        markers=True,
        color_discrete_map={
            "Movie": MOVIE_COLOR,
            "TV Show": TV_SHOW_COLOR,
        },
        title="Netflix Content Releases Over Time",
    )

    figure.update_layout(
        xaxis_title="Release Year",
        yaxis_title="Number of Titles",
    )

    return figure

def create_director_chart(director_counts):
    """Create top directors chart."""

    figure = px.bar(
        director_counts,
        x="Count",
        y="Director",
        orientation="h",
        color="Count",
        text="Count",
        color_continuous_scale="Reds",
        title="Top 10 Directors",
    )

    figure.update_layout(
        coloraxis_showscale=False,
    )

    return figure

def create_actor_chart(actor_counts):
    """Create top cast members chart."""

    figure = px.bar(
        actor_counts,
        x="Count",
        y="Actor",
        orientation="h",
        color="Count",
        text="Count",
        color_continuous_scale="Reds",
        title="Top 10 Cast Members",
    )

    figure.update_layout(
        coloraxis_showscale=False,
    )

    return figure

def create_world_map(map_data):
    """Create Plotly choropleth country map."""

    figure = px.choropleth(
        map_data,
        locations="Country",
        locationmode="country names",
        color="Count",
        hover_name="Country",
        color_continuous_scale="Reds",
        projection="natural earth",
        title="Netflix Content-Producing Countries",
    )

    figure.update_layout(
        height=550,
        margin=dict(l=0, r=0, t=50, b=0),
    )

    return figure

def create_duration_histogram(df):
    """
    Create Seaborn + Matplotlib movie duration histogram.
    """

    movie_durations = df[
        df["movie_duration_minutes"].notna()
    ]

    if movie_durations.empty:
        return None

    figure, axis = plt.subplots(figsize=(10, 5))

    sns.histplot(
        data=movie_durations,
        x="movie_duration_minutes",
        bins=30,
        kde=True,
        color=NETFLIX_RED,
        ax=axis,
    )

    axis.set_title("Movie Duration Distribution")
    axis.set_xlabel("Duration in Minutes")
    axis.set_ylabel("Number of Movies")

    return figure