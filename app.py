import streamlit as st

from src.analytics import (
    get_content_type_counts,
    get_overview_metrics,
    get_rating_counts,
    get_top_actors,
    get_top_countries,
    get_top_directors,
    get_top_genres,
    get_world_map_data,
    get_year_growth,
)
from src.charts import (
    create_actor_chart,
    create_content_type_chart,
    create_country_chart,
    create_director_chart,
    create_duration_histogram,
    create_genre_chart,
    create_rating_chart,
    create_world_map,
    create_year_growth_chart,
)
from src.data_loader import load_and_clean_data
from src.filters import apply_filters, create_sidebar_filters

# ==================================================
# 1. PAGE SETUP AND NETFLIX THEME
# ==================================================
st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #0E1117;
            color: white;
        }

        h1 {
            color: #E50914;
        }

        [data-testid="stSidebar"] {
            background-color: #141414;
        }

        [data-testid="stMetricValue"] {
            color: #E50914;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎬 Netflix Analytics Dashboard")

st.write(
    "Explore Netflix Movies and TV Shows using "
    "Python, Pandas, NumPy, Plotly, Matplotlib, Seaborn, and Streamlit."
)

# ==================================================
# 2. LOAD DATA
# ==================================================
df = load_and_clean_data()

# ==================================================
# 3. CREATE AND APPLY FILTERS
# ==================================================
(
    selected_types,
    selected_countries,
    selected_genres,
    selected_year_range,
) = create_sidebar_filters(df)

filtered_df = apply_filters(
    df,
    selected_types,
    selected_countries,
    selected_genres,
    selected_year_range,
)

st.sidebar.success(
    f"Active years: {selected_year_range[0]}–{selected_year_range[1]}"
)

st.sidebar.caption(
    f"Filtered titles: {filtered_df.shape[0]:,}"
)

if filtered_df.empty:
    st.warning(
        "No titles match the selected filters. "
        "Please choose a wider year range or different filters."
    )
    st.stop()

# ==================================================
# 4. KPI CARDS
# ==================================================
metrics = get_overview_metrics(filtered_df)

st.header("📊 Dataset Overview")

card1, card2, card3, card4 = st.columns(4)

card1.metric("Total Titles", f"{metrics['total_titles']:,}")
card2.metric("Movies", f"{metrics['movies']:,}")
card3.metric("TV Shows", f"{metrics['tv_shows']:,}")
card4.metric("Unique Genres", f"{metrics['unique_genres']:,}")

card5, card6, card7 = st.columns(3)

card5.metric("Unique Countries", f"{metrics['unique_countries']:,}")
card6.metric("Oldest Release Year", metrics["oldest_year"])
card7.metric("Latest Release Year", metrics["latest_year"])

# ==================================================
# 5. CONTENT TYPE AND RATING ANALYSIS
# ==================================================
st.header("🎥 Content and Rating Analysis")

content_counts = get_content_type_counts(filtered_df)
rating_counts = get_rating_counts(filtered_df)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.plotly_chart(
        create_content_type_chart(content_counts),
        use_container_width=True,
    )

with chart_col2:
    st.plotly_chart(
        create_rating_chart(rating_counts),
        use_container_width=True,
    )

# ==================================================
# 6. GENRE ANALYSIS
# ==================================================
st.header("🎭 Genre Analysis")

genre_counts = get_top_genres(filtered_df)

st.plotly_chart(
    create_genre_chart(genre_counts),
    use_container_width=True,
)

# ==================================================
# 7. COUNTRY ANALYSIS
# ==================================================
st.header("🌍 Country Analysis")

country_counts = get_top_countries(filtered_df)

st.plotly_chart(
    create_country_chart(country_counts),
    use_container_width=True,
)

# ==================================================
# 8. YEAR-WISE CONTENT GROWTH
# ==================================================
st.header("📅 Year-wise Content Growth")

year_growth = get_year_growth(filtered_df)

st.plotly_chart(
    create_year_growth_chart(year_growth),
    use_container_width=True,
)

# ==================================================
# 9. DIRECTOR AND ACTOR ANALYSIS
# ==================================================
st.header("🎬 Director and Actor Analysis")

director_counts = get_top_directors(filtered_df)
actor_counts = get_top_actors(filtered_df)

director_col, actor_col = st.columns(2)

with director_col:
    if director_counts.empty:
        st.info("No director information is available.")
    else:
        st.plotly_chart(
            create_director_chart(director_counts),
            use_container_width=True,
        )

with actor_col:
    if actor_counts.empty:
        st.info("No cast information is available.")
    else:
        st.plotly_chart(
            create_actor_chart(actor_counts),
            use_container_width=True,
        )

# ==================================================
# 10. WORLD MAP
# ==================================================
st.header("🗺️ Netflix Content World Map")

map_data = get_world_map_data(filtered_df)

st.plotly_chart(
    create_world_map(map_data),
    use_container_width=True,
)

# ==================================================
# 11. DOWNLOAD FILTERED DATA
# ==================================================
st.header("📥 Download Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Netflix Dataset",
    data=csv_data,
    file_name="filtered_netflix_data.csv",
    mime="text/csv",
)

# ==================================================
# 12. BUSINESS INSIGHTS
# ==================================================
st.header("💡 Dashboard Insights")

top_genre = genre_counts.iloc[-1]["Genre"]
top_country = country_counts.iloc[-1]["Country"]

st.success(
    f"""
    ✅ **Movies** represent {metrics["movies"]:,} of
    {metrics["total_titles"]:,} selected titles.

    ✅ The leading genre is **{top_genre}**.

    ✅ The leading content-producing country is **{top_country}**.

    ✅ The selected content covers releases from
    **{metrics["oldest_year"]}** to **{metrics["latest_year"]}**.
    """
)

# ==================================================
# 13. DATA PREVIEW
# ==================================================
st.header("🔎 Filtered Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True,
)

# ==================================================
# 14. DATA QUALITY AND DURATION CHART
# ==================================================
with st.expander("🧹 View Missing Values Report"):
    missing_values = df.isna().sum().reset_index()
    missing_values.columns = ["Column", "Missing Values"]

    st.dataframe(
        missing_values,
        use_container_width=True,
    )

with st.expander("⏱️ Movie Duration Distribution"):
    duration_figure = create_duration_histogram(filtered_df)

    if duration_figure is None:
        st.info("No movie duration data is available for this selection.")
    else:
        st.pyplot(duration_figure)