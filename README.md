# Real-Time Quant Analytics Dashboard

This project is a real-time analytical application built as part of a **Quant Developer evaluation**.  
It ingests **live tick-level market data** from Binance via WebSocket, performs statistical arbitrage–style analytics, and visualizes the results through an interactive dashboard.

The focus is on **end-to-end system design**: ingestion → aggregation → analytics → visualization → alerting.

---

## 🚀 Features

- **Live Market Data**
  - Real-time trade data from Binance WebSocket
  - Tick-level ingestion (timestamp, price, quantity)

- **Time-Based Aggregation**
  - Resampling into configurable intervals: **1s, 1m, 5m**
  - OHLC-style last price and aggregated volume

- **Quantitative Analytics**
  - OLS-based hedge ratio estimation
  - Spread computation
  - Rolling Z-score
  - Rolling correlation
  - Augmented Dickey-Fuller (ADF) test for stationarity

- **Interactive Dashboard**
  - Symbol selection
  - Rolling window controls
  - Dynamic charts (prices, spread, z-score, correlation)
  - Rule-based alerts (e.g. Z-score threshold)

- **Data Export**
  - Download processed analytics as CSV for offline research

---

## 🧠 Why This Matters

This application mirrors how **statistical arbitrage and research desks** monitor live relationships between correlated instruments.  
Rather than plotting raw prices, it surfaces **actionable diagnostics** used to evaluate mean-reversion opportunities.

---

## 🛠 Tech Stack

- **Language**: Python
- **Frontend**: Streamlit
- **Data Processing**: Pandas
- **Statistical Modeling**: Statsmodels
- **Storage**: SQLite
- **Market Data**: Binance WebSocket API

---

## 🏗 Architecture Overview

