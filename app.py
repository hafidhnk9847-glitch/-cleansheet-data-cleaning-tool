
import streamlit as st
import pandas as pd

st.title("CleanSheet")
st.write("Smart Data Cleaning Tool")

st.info("Upload a CSV or Excel file to get started.")

uploaded_file = st.file_uploader(
    "Choose your file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")
    st.subheader("Your Data")
    st.dataframe(df)

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])
    st.subheader("Data Cleaning")

st.write("Duplicate rows:", df.duplicated().sum())

if st.button("Remove Duplicate Rows"):
    df = df.drop_duplicates()
    st.success("Duplicate rows removed!")
    st.dataframe(df)
    st.write("Rows after cleaning:", df.shape[0])
