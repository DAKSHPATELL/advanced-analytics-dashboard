# Project 1: Global Supply Chain Command Center

## Overview
This is an enterprise-grade **Business Intelligence Dashboard** built with **Streamlit**. It visualizes complex supply chain data, including geospatial logistics, sales performance, and inventory health. It also includes an integrated **Time-Series Forecasting** module using Facebook Prophet.

## Key Features
- **Interactive Dashboard**: Built with Streamlit for real-time filtering and interaction.
- **Geospatial Analytics**: Uses **PyDeck** (Deck.gl) for 3D Hexagon maps of shipment concentrations globally.
- **AI Forecasting**: Implements **Prophet** to predict future sales trends based on historical data.
- **Dynamic Data Generation**: Includes a robust synthetic data generator (`data_generator.py`) that simulates realistic supply chain scenarios (seasonality, regional variance).

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run dashboard.py
   ```
3. The dashboard will open in your browser (usually `http://localhost:8501`).

## Tech Stack
- **Frontend**: Streamlit
- **Visualization**: Plotly Express, PyDeck
- **ML/Forecasting**: Prophet
- **Data**: Pandas, NumPy, Faker
