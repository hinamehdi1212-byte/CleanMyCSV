import pandas as pd
import streamlit as st

st.title("CleanMyCSV")
st.write("Upload a messy CSV file and get a clean one.")

# 1. Get the data
file = st.file_uploader("Upload your CSV file", type="csv")

if file is None:
    st.info("No file yet, so the sample data is shown.")
    file = "data/students.csv"

try:
    df = pd.read_csv(file)
except Exception:
    st.error("This file could not be read. Please upload a valid UTF-8 CSV file.")
    st.stop()

st.subheader("Original data")
st.dataframe(df)

# 2. Check the problems
st.subheader("Problems found")
st.write("Repeated rows:", int(df.duplicated().sum()))
st.write("Empty values:", int(df.isnull().sum().sum()))

# 3. Clean the data
clean = df.drop_duplicates().copy()

for column in clean.select_dtypes(include="number").columns:
    clean[column] = clean[column].fillna(clean[column].median())

for column in clean.select_dtypes(exclude="number").columns:
    clean[column] = clean[column].fillna("Unknown")

st.subheader("Clean data")
st.dataframe(clean)

# 4. Chart
numbers = clean.select_dtypes(include="number").columns

if len(numbers) > 0:
    st.subheader("Chart")
    choice = st.selectbox("Choose a column", numbers)
    st.bar_chart(clean[choice].value_counts().sort_index())

# 5. Download
st.download_button(
    "Download clean CSV",
    clean.to_csv(index=False),
    file_name="clean_data.csv",
    mime="text/csv",
)
