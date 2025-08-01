import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
from scipy.constants import point
from streamlit import line_chart

# Configure Streamlit page
st.set_page_config(
    page_title="Covid 19 Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enable Altair dark theme
alt.themes.enable("dark")


df_covid = pd.read_csv('./data/covid.csv')

required_columns = ['Country/Region' , 'Population' , 'TotalCases','TotalDeaths']
if not all(col in df_covid for col in required_columns):
    st.error(f"Error CSV must contain the columns : {', '.join(required_columns)}")
    st.stop()

df_covid['Population'] = pd.to_numeric(df_covid['Population'] , errors = 'coerce')
df_covid['TotalCases'] = pd.to_numeric(df_covid['TotalCases'] , errors = 'coerce')
df_covid['TotalDeaths'] = pd.to_numeric(df_covid['TotalDeaths'] ,errors = 'coerce')


st.title('Covid 19 Dashboard')

#Sidebar for country/region search
st.sidebar.header("Search and Filter")
country_option = sorted(df_covid["Country/Region"].unique())
selected_option = st.sidebar.multiselect(
    "Search Country",
    options = country_option,
    default=[country_option[0] if country_option else []],
    help = "Select one or more countries to display data"
)

filter_df = df_covid[
    (df_covid["Country/Region"].isin(selected_option))
]

if not selected_option:
    st.warning("Please select at least one country to display data")

else:
    col1 , col2 = st.columns(2)

    with col1 :
        st.subheader("Total Cases in each Country")
        fig = px.bar(
            data_frame=filter_df,
            x= "Country/Region",
            y ="TotalCases",
            color="Country/Region",
            title = f"Total cases in Country/Region.",
            width = 600,
            height = 400
        )
        st.plotly_chart(fig , use_container_width=True)

    with col2 :
        st.subheader("Total Deaths in each Country")
        fig = px.bar(
            data_frame=filter_df,
            x="Country/Region",
            y="TotalDeaths",
            color="Country/Region",
            title=f"Total Deaths in Country/Region.",
            width=600,
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)