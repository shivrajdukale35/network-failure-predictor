
# Network Failure Predictor (NFP)

An intelligent network monitoring and early-warning research
prototype using Python, Machine Learning and network analytics.

## Overview

Network Failure Predictor analyzes network performance
metrics to identify abnormal behavior and estimate failure risk.

The system combines statistical analysis, Isolation Forest
anomaly detection and Random Forest classification.

## Key Features

- TCP connection latency monitoring
- Network jitter calculation
- Connection failure rate analysis
- Machine learning anomaly detection
- Random Forest failure classification
- Weighted network risk scoring
- Interactive Streamlit dashboard
- Automated unit testing

## Technology Stack

- Python
- NumPy and Pandas
- Scikit-learn
- Streamlit
- Psutil
- Pytest

## Project Structure

network-failure-predictor/
|
|-- app.py
|-- src/
|   |-- collector.py
|   |-- metrics.py
|   |-- anomaly_detector.py
|   |-- risk_scorer.py
|   |-- train_model.py
|   |-- predictor.py
|
|-- data/
|   |-- generate_dataset.py
|
|-- tests/
|   |-- test_risk_scorer.py
|   |-- test_predictor.py
|
|-- models/
|-- requirements.txt
|-- README.md
|-- LICENSE

## Installation

Clone the repository:

git clone https://github.com/shivrajdukale35/network-failure-predictor.git

Navigate into the project:

cd network-failure-predictor

Install dependencies:

pip install -r requirements.txt

## Generate Dataset

python -m data.generate_dataset

## Train Model

python -m src.train_model

## Run Dashboard

streamlit run app.py

## Run Tests

python -m pytest tests/ -v

## Machine Learning

The project uses:

1. Isolation Forest for anomaly detection.
2. Random Forest for network failure classification.
3. Precision, recall, F1-score and confusion matrix
   for model evaluation.

## Limitations

The initial training dataset is synthetic.
Model predictions are experimental and are not
validated real-world failure probabilities.

TCP connection failures are not equivalent to
ICMP packet loss.

## Future Improvements

- Real network traffic analysis
- Time-series forecasting
- Explainable AI
- Automated alert notifications
- Distributed network monitoring
- Real-world dataset validation

## License

MIT License
