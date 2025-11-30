import streamlit as st
import pandas as pd
import plotly.express as px
import pydeck as pdk
from prophet import Prophet
import data_generator

st.set_page_config(page_title="Global Supply Chain Command Center", layout="wide")

@st.cache_data
def load_data():
    # Generate fresh data on load
    return data_generator.generate_supply_chain_data(n_records=5000)

df = load_data()

# --- Sidebar ---
st.sidebar.title("Filters")
selected_region = st.sidebar.multiselect("Select Region", df['Region'].unique(), default=df['Region'].unique())
selected_product = st.sidebar.multiselect("Select Product", df['Product'].unique(), default=df['Product'].unique())

filtered_df = df[df['Region'].isin(selected_region) & df['Product'].isin(selected_product)]

# --- Header ---
st.title("🌍 Global Supply Chain Command Center")
st.markdown("Real-time analytics for logistics, sales, and inventory management.")

# --- KPIs ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("Avg Shipping Cost", f"${filtered_df['Shipping_Cost'].mean():.2f}")
col3.metric("Avg Delivery Time", f"{filtered_df['Delivery_Days'].mean():.1f} days")
col4.metric("Delayed Shipments", f"{filtered_df['Is_Delayed'].sum()} ({filtered_df['Is_Delayed'].mean():.1%})")

# --- Row 1: Geospatial & Sales Trends ---
c1, c2 = st.columns([2, 1])

with c1:
    st.subheader("Global Shipment Heatmap")
    # PyDeck for 3D visualization
    layer = pdk.Layer(
        "HexagonLayer",
        filtered_df,
        get_position=["Longitude", "Latitude"],
        auto_highlight=True,
        elevation_scale=50,
        pickable=True,
        elevation_range=[0, 3000],
        extruded=True,
        coverage=1,
    )
    view_state = pdk.ViewState(
        longitude=0,
        latitude=20,
        zoom=1,
        min_zoom=1,
        max_zoom=15,
        pitch=40.5,
        bearing=-27.36,
    )
    st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip={"text": "Concentration of shipments"}))

with c2:
    st.subheader("Sales by Product")
    fig_prod = px.pie(filtered_df, values='Sales', names='Product', hole=0.4)
    st.plotly_chart(fig_prod, use_container_width=True)

# --- Row 2: Forecasting ---
st.divider()
st.subheader("📈 Demand Forecasting (Prophet)")

# Aggregate data for forecasting
daily_sales = filtered_df.groupby('Date')['Sales'].sum().reset_index()
daily_sales.columns = ['ds', 'y']

if len(daily_sales) > 30:
    m = Prophet()
    m.fit(daily_sales)
    future = m.make_future_dataframe(periods=90)
    forecast = m.predict(future)
    
    fig_forecast = px.line(forecast, x='ds', y='yhat', title="90-Day Sales Forecast")
    fig_forecast.add_scatter(x=daily_sales['ds'], y=daily_sales['y'], mode='markers', name='Actual', opacity=0.3)
    st.plotly_chart(fig_forecast, use_container_width=True)
else:
    st.warning("Not enough data for forecasting.")

# --- Row 3: Inventory Analysis ---
st.subheader("Inventory vs. Delivery Delays")
fig_scatter = px.scatter(
    filtered_df, 
    x='Inventory', 
    y='Delivery_Days', 
    color='Region', 
    size='Sales', 
    hover_data=['Product'],
    title="Does Low Inventory Cause Delays?"
)
st.plotly_chart(fig_scatter, use_container_width=True)
