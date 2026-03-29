import streamlit as st
from modules.data_loader import load_data
from modules.indicators import add_indicators
from modules.strategy import generate_signals
from modules.predictor import predict_prices
from modules.backtesting import backtest
import plotly.graph_objects as go
from datetime import date
import numpy as np
import pandas as pd

st.title("📈 Ultimate Stock Analyzer")

tickers = st.text_input("Enter Stock Symbols (e.g., AAPL, TSLA)")

start_date = st.date_input("Start Date", date(2023, 1, 1))
end_date = st.date_input("End Date", date.today())

portfolio = []

if tickers:
    ticker_list = [t.strip().upper() for t in tickers.split(",")]

    for ticker in ticker_list:
        st.subheader(f"📊 {ticker}")

        data = load_data(ticker, start_date, end_date)

        if not data.empty:
            data = add_indicators(data)
            data = generate_signals(data)

            # Chart
            fig = go.Figure()
            fig.add_trace(go.Candlestick(
                x=data.index,
                open=data["Open"],
                high=data["High"],
                low=data["Low"],
                close=data["Close"]
            ))
            fig.add_trace(go.Scatter(x=data.index, y=data["SMA20"], name="SMA20"))
            fig.add_trace(go.Scatter(x=data.index, y=data["SMA50"], name="SMA50"))

            st.plotly_chart(fig)

            # Prediction
            st.subheader("🔮 Prediction")
            predictions = predict_prices(data)
            st.write(predictions)

            # Backtesting
            final_value = backtest(data)
            profit = final_value - 10000

            st.subheader("💰 Backtesting Result")
            st.write(f"Final Value: ₹{final_value:.2f}")
            st.write(f"Profit/Loss: ₹{profit:.2f}")

            # Portfolio tracking
            portfolio.append({"Stock": ticker, "Final Value": final_value})

        else:
            st.error(f"Invalid stock symbol: {ticker}")

    # Portfolio summary
    if portfolio:
        st.subheader("📊 Portfolio Summary")
        df = pd.DataFrame(portfolio)
        st.write(df)

        # Download option
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("📥 Download Portfolio", csv, "portfolio.csv", "text/csv")