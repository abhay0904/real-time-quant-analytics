import streamlit as st
import asyncio
import threading
import pandas as pd

from ingest import start_stream
from storage import load_ticks
from analytics import *

st.set_page_config(layout="wide")
st.title("📈 Real-Time Quant Analytics Dashboard")

symbols = st.multiselect(
    "Select Symbols",
    ["BTCUSDT", "ETHUSDT"],
    default=["BTCUSDT", "ETHUSDT"]
)

freq = st.selectbox("Resample Timeframe", ["1S", "1Min", "5Min"])
window = st.slider("Rolling Window", 20, 200, 50)
z_alert = st.number_input("Z-Score Alert Threshold", value=2.0)


def run_ws(symbols):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(start_stream(symbols))


if st.button("▶ Start Live Feed"):
    threading.Thread(
        target=run_ws,
        args=(symbols,),
        daemon=True
    ).start()
    st.success("Live feed started")


if len(symbols) == 2:
    df1 = load_ticks(symbols[0])
    df2 = load_ticks(symbols[1])

    if not df1.empty and not df2.empty:
        r1 = resample(df1, freq)
        r2 = resample(df2, freq)

        if len(r1) < window or len(r2) < window:
            st.warning("Waiting for more data...")
            st.stop()

        hedge = hedge_ratio(r1['price'], r2['price'])
        spread = compute_spread(r1['price'], r2['price'], hedge)
        z = zscore(spread, window)
        corr = rolling_corr(r1['price'], r2['price'], window)
        pval = adf_test(spread)

        col1, col2 = st.columns(2)

        col1.subheader("Prices")
        col1.line_chart(pd.DataFrame({
            symbols[0]: r1['price'],
            symbols[1]: r2['price']
        }))

        col2.subheader("Spread & Z-Score")
        col2.line_chart(pd.DataFrame({
            "Spread": spread,
            "Z-Score": z
        }))

        st.metric("ADF Test p-value", round(pval, 5))
        st.subheader("Rolling Correlation")
        st.line_chart(corr)

        if z.iloc[-1] > z_alert:
            st.error("🚨 Z-Score Alert Triggered!")

        st.download_button(
            "⬇ Download Spread CSV",
            spread.to_csv(),
            "spread.csv"
        )
