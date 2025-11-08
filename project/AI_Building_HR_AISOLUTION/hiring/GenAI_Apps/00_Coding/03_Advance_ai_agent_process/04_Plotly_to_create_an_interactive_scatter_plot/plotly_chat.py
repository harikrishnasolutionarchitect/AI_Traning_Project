# Save this file as `app.py`
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page setup
st.set_page_config(
    page_title="Plotly Interactive Scatter Plot",
    layout="wide",
)

st.title("Interactive Scatter Plot with Plotly and Streamlit")

# 2. Generate or load data
# This example uses the built-in iris dataset from Plotly Express
df = px.data.iris()

# 3. Create the Plotly figure
fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    size="petal_length",
    hover_data=["petal_width"],
)

# 4. Display the chart
st.header("The Plot")
event = st.plotly_chart(fig, key="iris", on_select="rerun", theme="streamlit")

# 5. Show selected data
st.header("Selected Data")
if event.selection:
    selected_indices = event.selection.point_indices
    selected_points_df = df.iloc[selected_indices]
    st.write(f"You have selected {len(selected_indices)} points:")
    st.dataframe(selected_points_df)
else:
    st.info("Select points on the chart to see the data.")

