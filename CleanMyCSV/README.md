# CleanMyCSV

A simple web app that cleans a messy CSV file.

## What it does
- Shows repeated rows and empty values
- Removes repeated rows
- Fills empty numbers with the middle value (median)
- Fills empty text with "Unknown"
- Shows a chart and lets you download the clean file

## Folders
- `data/` sample CSV file
- `notebook/` step-by-step cleaning notebook
- `app.py` the web app

## How to run
Open Command Prompt inside this folder and type:

    pip install -r requirements.txt
    streamlit run app.py

## Tools
Python, pandas, matplotlib, Streamlit
