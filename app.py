

import streamlit as st
import pandas as pd
import psutil
import time

from src.collector import measure_latency
from src.metrics import calculate_jitter
from src.risk_scorer import calculate_risk
from src.predictor import NetworkPredictor

st.set_page_config(
    page_title="Network Failure Predictor",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Network Failure Predictor")
st.caption("Intelligent Network Monitoring and Early Warning System")

st.sidebar.header("Monitoring Configuration")

host = st.sidebar.text_input("Target Host", "1.1.1.1")
attempts = st.sidebar.slider("Measurement Attempts", 5, 30, 10)
bandwidth = st.sidebar.slider(
    "Bandwidth Usage (%)", 0, 100, 50
)

if st.button("🚀 Start Network Analysis", type="primary"):

    latencies = []
    failures = []

    progress = st.progress(0)
    status = st.empty()

    for i in range(attempts):

        result = measure_latency(
            host=host,
            attempts=1
        )

        if result["average_latency"] is not None:
            latencies.append(result["average_latency"])
            failures.append(0)
        else:
            failures.append(1)

        progress.progress((i + 1) / attempts)
        status.write(f"Analyzing measurement {i + 1}/{attempts}")

        time.sleep(0.1)

    progress.empty()
    status.empty()

    total_failures = sum(failures)
    failure_rate = (total_failures / attempts) * 100

    latency = (
        sum(latencies) / len(latencies)
        if latencies else None
    )

    jitter = calculate_jitter(latencies)

    cpu_usage = psutil.cpu_percent(interval=0.2)
    memory_usage = psutil.virtual_memory().percent

    st.success("Network analysis completed!")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average Latency",
        f"{latency:.2f} ms" if latency is not None else "Unavailable"
    )

    col2.metric("Jitter", f"{jitter:.2f} ms")
    col3.metric("Connection Failures", f"{total_failures}/{attempts}")
    col4.metric("CPU Usage", f"{cpu_usage:.1f}%")

    st.metric("Memory Usage", f"{memory_usage:.1f}%")

    if latency is not None:

        risk = calculate_risk(
            latency=latency,
            jitter=jitter,
            failure_rate=failure_rate,
            is_anomaly=False
        )

        st.subheader("Network Risk Assessment")

        st.progress(risk["risk_score"] / 100)

        st.write(
            f"Risk Score: **{risk['risk_score']}/100**"
        )

        st.write(
            f"Risk Level: **{risk['risk_level']}**"
        )

        st.subheader("Machine Learning Prediction")

        metrics = {
            "latency": latency,
            "jitter": jitter,
            "packet_loss": failure_rate,
            "bandwidth_usage": bandwidth,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage
        }

        try:
            predictor = NetworkPredictor()
            prediction = predictor.predict(metrics)

            st.write(
                "Prediction: **" + prediction["prediction"] + "**"
            )

            st.metric(
                "Estimated Failure Probability",
                f"{prediction['failure_probability']}%"
            )

            st.caption(
                "Prediction window: " +
                prediction["prediction_window"]
            )

        except FileNotFoundError:
            st.warning(
                "Trained model not found. Run "
                "`python -m src.train_model` locally first."
            )

        except Exception as error:
            st.error(f"Prediction error: {error}")

        st.subheader("Latency History")

        if latencies:
            chart_data = pd.DataFrame({
                "Measurement": range(1, len(latencies) + 1),
                "Latency (ms)": latencies
            })

            st.line_chart(
                chart_data.set_index("Measurement")
            )

        st.subheader("Risk Components")
        st.bar_chart(risk["components"])

    else:
        st.error("Unable to establish a connection to the target host.")

    st.subheader("System Diagnostics")

    st.write(f"Target: {host}")
    st.write(f"Connection failure rate: {failure_rate:.2f}%")
    st.write(f"CPU utilization: {cpu_usage:.2f}%")
    st.write(f"Memory utilization: {memory_usage:.2f}%")
    st.write(f"Bandwidth usage input: {bandwidth}%")

    st.caption(
        "Research prototype: TCP failures are not ICMP packet loss. "
        "The training dataset is synthetic, so predictions are "
        "experimental and are not validated real-world failure probabilities."
    )

else:
    st.info("Click Start Network Analysis to begin.")
