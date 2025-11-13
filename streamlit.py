import streamlit as st
import pandas as pd
import altair as alt

st.title("Discover How Simple Hygiene Practices Saved Hundreds of Lives")

st.text("Around the 1840s, Dr. Semmelweis discovered that proper hygiene from handwashing could cut maternal deaths by 90%. The chart below displays his findings from the data that he had collected from 1841 to 1849.")

# Load CSV
df = pd.read_csv(r"C:\Users\chris\Downloads\yearly_deaths_by_clinic-1.csv")

# Ensure Year is numeric
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Calculate mortality rate (as a percentage)
# Replace 'Births' with the correct column if different
df['Mortality_Rate'] = (df['Deaths'] / df['Birth']) * 100


# Create line chart
chart = alt.Chart(df).mark_line(point=True).encode(
    x=alt.X("Year:O", title="Year"),   # :O for categorical years
    y=alt.Y("Mortality_Rate:Q", title="Mortality Rate (%)"),
    color=alt.Color("Clinic:N", title="Clinic"),
    tooltip=["Year", "Clinic", "Mortality_Rate"]
).properties(
    width=700,
    height=400,
    title="Yearly Mortality Rate by Clinic"
)

st.altair_chart(chart, use_container_width=True)

st.markdown("""
<p style='font-size:20px;'>
<b>Insights
</p>
""", unsafe_allow_html=True)

st.markdown("""
        - Clinic 1 had a significantly higher mortality rate than clinic 2.
        - After the discovery that handwashing reduces the number of deaths within clinics in 1847, mortality rates fell dramatically by over 90%.
            """)

st.markdown("""
<div style='
    background-color: #d4edda;  /* light green */
    color: #155724;             /* dark green text */
    padding: 15px;
    border-radius: 8px;
    border: 1px solid #c3e6cb;
'>
This data was crucial for Dr. Semmelweis because Clinic 1, where doctors handled corpses, had consistently higher maternal deaths than Clinic 2, where midwives never did. The second graph highlights how simple hygiene practices could drastically reduce these deaths.
</div>
""", unsafe_allow_html=True)

