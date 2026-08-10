# 🎬 Netflix Analytics Dashboard

> 🚀 Transform Netflix data into actionable insights through interactive analytics, dynamic visualizations, and real-time data exploration.

An interactive analytics dashboard built using **Python**, **Streamlit**, **Pandas**, **NumPy**, **Plotly**, **Matplotlib**, and **Seaborn** to analyze Netflix Movies and TV Shows data.

---

## 🌟 Project Highlights

✅ End-to-End Data Analytics Project

✅ Interactive Streamlit Dashboard

✅ Real-World Netflix Dataset

✅ Data Cleaning & Feature Engineering

✅ Dynamic KPI Metrics

✅ Interactive Plotly Visualizations

✅ Global Content Distribution Analysis

✅ Downloadable Filtered Reports

✅ Business Insights & Trend Discovery

✅ Recruiter-Friendly Portfolio Project

---

## 📌 Project Overview

Explore Netflix's vast content library through an engaging analytics experience.

The Netflix Analytics Dashboard transforms raw Netflix data into meaningful insights using dynamic filters, KPI cards, interactive charts, and visual storytelling. Users can analyze trends across movies, TV shows, genres, ratings, countries, directors, cast members, and release years with just a few clicks.

### 🔍 What You Can Discover

📈 Netflix Content Growth Trends

🎭 Most Popular Genres

🌍 Top Content-Producing Countries

🎬 Movies vs TV Shows Distribution

⭐ Rating Analysis

🎥 Top Directors

🎭 Frequently Featured Cast Members

🗺️ Global Netflix Content Map

⏱️ Movie Duration Patterns

---

## 🚀 Features

### 📊 Dashboard KPIs

- Total Netflix Titles
- Total Movies
- Total TV Shows
- Unique Genres
- Unique Countries
- Oldest Release Year
- Latest Release Year

### 🎛️ Interactive Filters

Filter content by:

- Content Type
- Country
- Genre
- Release Year Range

All charts, KPIs, maps, and tables update dynamically based on selected filters.

### 📈 Visual Analytics

- Movies vs TV Shows Donut Chart
- Rating Distribution Analysis
- Top 10 Genres
- Top 10 Countries
- Year-wise Content Growth
- Top Directors Analysis
- Top Cast Members Analysis
- Interactive World Map
- Movie Duration Distribution
- Missing Values Report

### 📥 Export Data

Download filtered Netflix data as a CSV file for further analysis.

---

## 🛠️ Technology Stack

### Programming & Data Analysis

- Python
- Pandas
- NumPy

### Data Visualization

- Plotly
- Matplotlib
- Seaborn

### Dashboard Development

- Streamlit

### Version Control

- Git
- GitHub

---

## 📂 Project Structure

```text
Netflix-Analytics-Dashboard/
│
├── data/
│   └── raw/
│       └── netflix_titles.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── filters.py
│   ├── analytics.py
│   └── charts.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

### 📁 Folder Overview

📊 **data/**  
Stores the Netflix dataset used for analysis.

⚡ **src/**  
Contains reusable modules for data loading, cleaning, analytics, filtering logic, and visualization.

🎨 **app.py**  
Main Streamlit application that powers the dashboard.

📦 **requirements.txt**  
Contains all required project dependencies.

📝 **README.md**  
Project documentation and setup guide.

---

## 📊 Dataset

**Dataset Name:** Netflix Movies and TV Shows

**Source:** Kaggle

**Dataset Link:**  
https://www.kaggle.com/datasets/shivamb/netflix-shows

### Dataset Columns

- show_id
- type
- title
- director
- cast
- country
- date_added
- release_year
- rating
- duration
- listed_in
- description

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/Netflix-Analytics-Dashboard.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd Netflix-Analytics-Dashboard
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

### 4️⃣ Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows CMD**

```cmd
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Download Dataset

Place the downloaded dataset in:

```text
data/raw/netflix_titles.csv
```

### 7️⃣ Run the Dashboard

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🧹 Data Cleaning & Preprocessing

The project performs multiple preprocessing steps:

### Data Cleaning

- Removes duplicate records
- Handles missing values
- Standardizes formats
- Converts date columns to datetime format

### Duration Extraction

```text
90 min      → 90
2 Seasons   → 2
```

### Feature Engineering

Creates separate fields for:

- Movie Duration (Minutes)
- TV Show Seasons

### Data Transformation

Splits comma-separated values for:

- Genres
- Countries
- Directors
- Cast Members

to enable deeper analysis and richer visualizations.

---

## 📈 Business Insights Generated

The dashboard helps uncover insights such as:

- Movies dominate Netflix's content catalog.
- Netflix experienced rapid content growth after 2015.
- The United States produces a significant share of available content.
- International Movies and Dramas rank among the most common categories.
- Certain directors and actors frequently appear across Netflix titles.
- Netflix follows a strong global content strategy through international content expansion.

---

## 🖼️ Dashboard Modules

### 1. KPI Overview
Monitor key Netflix content metrics.

### 2. Content Type Analysis
Compare Movies and TV Shows.

### 3. Rating Analysis
Understand content classification distributions.

### 4. Genre Analysis
Identify trending and popular genres.

### 5. Country Analysis
Explore content production by country.

### 6. Content Growth Analysis
Track Netflix content expansion over time.

### 7. Director Analysis
Discover leading content creators.

### 8. Cast Analysis
Identify frequently featured actors.

### 9. Interactive World Map
Visualize global Netflix content distribution.

### 10. Dataset Export
Download filtered data instantly.

### 11. Missing Values Report
Analyze dataset completeness and quality.

### 12. Dataset Preview
View filtered records in tabular format.

---

## 📸 Dashboard Preview

Add screenshots after running the application.

```text
assets/dashboard-home.png

assets/analytics-overview.png

assets/world-map-analysis.png
```

---

## 🎯 Skills Demonstrated

✅ Python Programming

✅ Data Cleaning & Preprocessing

✅ Exploratory Data Analysis (EDA)

✅ Feature Engineering

✅ Data Visualization

✅ Dashboard Development

✅ Business Intelligence Reporting

✅ Streamlit Application Development

✅ Pandas & NumPy Analytics

✅ End-to-End Data Analytics Workflow

---

## 💡 Future Enhancements

- Streamlit Cloud Deployment
- Content Recommendation Engine
- Sentiment Analysis on Descriptions
- Forecasting Content Growth Trends
- Advanced Country Comparison Dashboard
- Database Integration
- User Authentication
- Automated Testing
- Enhanced UI/UX and Branding

---

## 📄 License

This project is intended for educational, learning, and portfolio purposes.

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share it with others

💡 Explore the code and build upon it

---

### 🚀 Built with Python, Streamlit, Pandas, NumPy, Plotly, Matplotlib & Seaborn