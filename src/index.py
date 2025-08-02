from idlelib.debugobj import dispatch

import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
from scipy.constants import point
from streamlit import line_chart, title

# Configure Streamlit page
st.set_page_config(
    page_title="Covid 19 Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enable Altair dark theme
alt.themes.enable("dark")


df_covid = pd.read_csv('./data/covid.csv')

required_columns = ['Country/Region' , 'Population' , 'TotalCases','TotalDeaths','iso_alpha']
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
map_df = df_covid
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

st.header("Global Distribution")

col3 ,col4 = st.columns(2)
with col3:
    st.subheader("Total Cases World Map")
    fig_cases = px.choropleth(
        data_frame= map_df,
        locations="iso_alpha",
        color= "Country/Region",
        hover_name= "Country/Region",
        color_continuous_scale=px.colors.sequential.Viridis,
        title= "Global Total COVID-19 Cases",
        width=600,
        height= 400
    )
    st.plotly_chart(fig_cases , use_container_width= True)
with col4:
    st.subheader("TotalDeaths World Map")
    fig_cases = px.choropleth(
        data_frame= map_df,
        locations= "iso_alpha",
        color = "Country/Region",
        hover_name= "Country/Region",
        color_continuous_scale=px.colors.sequential.Magma,
        title = "Global Total COVID-19 Deaths",
        width= 600,
        height=400
    )
    st.plotly_chart(fig_cases , use_container_width=True)


st.subheader("Filtered Table")
st.dataframe(filter_df[["Country/Region" ,"Population", "TotalCases","TotalDeaths","iso_alpha"]],use_container_width=True)