
import streamlit as st
import pandas as pd
import time

from src.collector import measure_latency
from src.metrics import calculate_jitter
from src.risk_scorer import calculate_risk

st.set_page_config(
    page_title="Network Failure Predictor",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Network Failure Predictor")
st.caption("Intelligent Network Monitoring & Risk Analysis")

st.sidebar.header("Monitoring Settings")

host = st.sidebar.text_input("Target Host", "1.1.1.1")
attempts = st.sidebar.slider("Measurement Attempts", 5, 30, 10)

if st.button("🚀 Start Network Analysis", type="primary"):

    latencies = []
    failures = []

    progress = st.progress(0)
    status = st.empty()

    for i in range(attempts):
        result = measure_latency(host=host, attempts=1)

        if result["average_latency"] is not None:
            latencies.append(result["average_latency"])
            failures.append(0)
        else:
            failures.append(1)

        progress.progress((i + 1) / attempts)
        status.write(f"Collecting measurement {i + 1}/{attempts}")
        time.sleep(0.1)

    total_failures = sum(failures)
    failure_rate = (total_failures / attempts) * 100

    latency = (
        sum(latencies) / len(latencies)
        if latencies else 0
    )

    jitter = calculate_jitter(latencies)

    risk = calculate_risk(
        latency=latency,
        jitter=jitter,
        failure_rate=failure_rate,
        is_anomaly=False
    )

    st.success("Network analysis completed!")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Average Latency", f"{latency:.2f} ms")
    col2.metric("Jitter", f"{jitter:.2f} ms")
    col3.metric("Connection Failures", f"{total_failures}/{attempts}")
    col4.metric("Failure Risk", f"{risk['risk_score']}/100")

    st.subheader("Network Health Assessment")

    st.progress(risk["risk_score"] / 100)

    st.write("Risk Level:", risk["risk_level"])

    st.subheader("Network Latency History")

    if latencies:
        chart_data = pd.DataFrame({
            "Measurement": range(1, len(latencies) + 1),
            "Latency (ms)": latencies
        })

        st.line_chart(
            chart_data.set_index("Measurement")
        )
    else:
        st.warning("No successful network connections.")

    st.subheader("Risk Component Analysis")

    st.bar_chart(risk["components"])

    st.subheader("Diagnostic Report")

    for metric, score in risk["components"].items():
        st.write(f"**{metric}:** {score}/100")

    st.caption(
        "Risk score is a heuristic indicator, not a calibrated "
        "probability of future network failure. "
        "Failed attempts are TCP connection failures, not ICMP packet loss."
    )

else:
    st.info("Click Start Network Analysis to begin monitoring.")
