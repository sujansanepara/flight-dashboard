import streamlit as st
from db import DB
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

db = DB()

st.sidebar.title('Flights Analytics')

user_option = st.sidebar.selectbox('Menu',['Select One','Check Flights','Analytics'])

if user_option == 'Check Flights':
    st.title('Check Flights')

    col1,col2 = st.columns(2)

    city = db.fetch_city_names()
    if not city:
        st.error("No city data available")

    with col1:
        source = st.selectbox('Source',sorted(city))
    with col2:
        destination = st.selectbox('Destination', sorted(city))

    if st.button('Search'):
        if source == destination:
            st.error("Source and Destination cannot be same")
        else:
            with st.spinner("Fetching flights..."):
                results = db.fetch_all_flights(source, destination)     
            if len(results) == 0:
                st.warning("No flights found")
            else:
                df = pd.DataFrame(results, columns=["Airline", "Route", "Dep_Time", "Duration", "Price"])
                st.dataframe(df, use_container_width=True)

elif user_option == 'Analytics':
    st.title("Flight Analytics")

    airline, frequency = db.fetch_airline_frequency()
    fig = go.Figure(
        go.Pie(
            labels=airline,
            values=frequency,
            hoverinfo="label+percent",
            textinfo="percent+label"
        ))

    st.header("Airline distribution")
    st.plotly_chart(fig)

    city, frequency1 = db.busy_airport()
    fig = px.bar(
        x=city,
        y=frequency1,
        labels={'x': 'City', 'y': 'Number of Flights'}
    )

    st.header("Busy Airports")
    st.plotly_chart(fig, theme="streamlit", use_container_width=True)

    date, frequency2 = db.daily_frequency()

    fig = px.line(
        x=date,
        y=frequency2,
        labels={'x': 'Date', 'y': 'Flights'}
    )

    st.header("Daily Flight Trend")
    st.plotly_chart(fig, theme="streamlit", use_container_width=True)

else:
    st.title('Flight Dashboard Project ✈️')
    st.write("Use sidebar to explore flights and analytics.")