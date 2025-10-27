import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("data/owid-co2-data.csv")

# Filter countries with valid CO₂ data
df = df.dropna(subset=['co2'])
countries = df['country'].unique()

# Sidebar for country selection
selected_country = st.sidebar.selectbox("Select a country", sorted(countries))

# Filter data for selected country
country_df = df[df['country'] == selected_country]

# Dashboard title
st.title(f"CO₂ Emissions Dashboard - {selected_country}")

# Line chart
fig = px.line(
    country_df,
    x='year',
    y='co2',
    title=f"CO₂ Emissions Over Time in {selected_country}",
    labels={'co2': 'CO₂ Emissions (million tonnes)', 'year': 'Year'}
)
st.plotly_chart(fig)

# Summary statistics
st.subheader("Summary Statistics")
st.write(f"Total records: {len(country_df)}")
st.write(f"Peak emissions: {country_df['co2'].max():.2f} million tonnes in {country_df.loc[country_df['co2'].idxmax(), 'year']}")
st.write(f"Average emissions: {country_df['co2'].mean():.2f} million tonnes")