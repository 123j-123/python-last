import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 COVID Research Explorer")

# Load the data
df = pd.read_csv("metadata.csv", low_memory=False)
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Filter years
year_range = st.slider("Select Year Range", 2019, 2022, (2020, 2021))
filtered_df = df[df['year'].between(*year_range)]

# Plot
st.subheader("Publications Over Time")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
st.pyplot(fig)

# Show sample data
st.subheader("Sample Data")
st.write(filtered_df[['title', 'journal', 'publish_time']].head())
