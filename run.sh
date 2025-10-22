#!/bin/bash
# Activate virtual environment and run the Streamlit app
source "$(dirname "$0")/.venv/bin/activate"
streamlit run app.py