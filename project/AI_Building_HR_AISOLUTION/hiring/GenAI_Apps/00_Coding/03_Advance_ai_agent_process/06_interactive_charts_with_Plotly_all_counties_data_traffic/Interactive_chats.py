import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(layout="wide")
st.title("Interactive Plotly Scatter Plot")

# Load built-in Gapminder dataset from Plotly Express
@st.cache_data
def get_plotly_data():
    df = px.data.gapminder()
    return df

df = get_plotly_data()

# Add interactive widgets
st.sidebar.header("Filter Data")
year = st.sidebar.slider("Select Year", 1952, 2007, 2007)
continent = st.sidebar.selectbox("Select Continent", df["continent"].unique())

# Filter data based on user input
filtered_df = df[(df["year"] == year) & (df["continent"] == continent)]

# Create the interactive Plotly chart
fig = px.scatter(
    filtered_df,
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="country",
    hover_name="country",
    log_x=True,
    size_max=60,
    title=f"Life Expectancy vs GDP ({continent}, {year})"
)

# Display the chart in Streamlit
st.plotly_chart(fig, use_container_width=True)
