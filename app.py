import streamlit as st
import pandas as pd
from clean_browseai import clean_csv  # we'll update this next

st.set_page_config(page_title="BrowseAI CSV Cleaner", layout="centered")
st.title("📦 BrowseAI CSV Cleaner")

uploaded_file = st.file_uploader("Upload your raw BrowseAI CSV file", type="csv")

if uploaded_file is not None:
    cleaned_df = clean_csv(uploaded_file)  # pass file directly
    st.success("✅ File cleaned successfully!")
    st.dataframe(cleaned_df)

    st.download_button(
        label="📥 Download Cleaned CSV",
        data=cleaned_df.to_csv(index=False),
        file_name="cleaned_browseai.csv",
        mime="text/csv"
    )
