import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="KCET College Predictor")
st.title("KCET Engineering College Predictor")

DATA_PATH = "data"

files = [
    "cet2020.csv",
    "cet2021.csv",
    "cet2022.csv",
    "cet2023.csv",
    "cet2024.csv"
]

@st.cache_data
def load_data():
    dfs = []
    for file in files:
        path = os.path.join(DATA_PATH, file)
        df = pd.read_csv(path)
        df["Year"] = file[-8:-4]
        dfs.append(df)

    data = pd.concat(dfs, ignore_index=True)
    data = data.dropna(subset=["College Name", "Branch"])
    return data

data = load_data()

category_columns = [col for col in data.columns if col not in [
    "College Code", "College Name", "Branch", "Year"
]]

rank = st.number_input("Enter KCET Rank", min_value=1)
category = st.selectbox("Category", category_columns)
branch = st.selectbox("Preferred Branch", sorted(data["Branch"].unique()))

if st.button("Predict Colleges"):

    filtered = data[data["Branch"] == branch]
    results = []

    for college in filtered["College Name"].unique():
        college_data = filtered[filtered["College Name"] == college]
        cutoff_values = college_data[category].dropna()

        if len(cutoff_values) == 0:
            continue

        avg_cutoff = cutoff_values.mean()

        if rank <= avg_cutoff:
            results.append((college, int(avg_cutoff)))

    results = sorted(results, key=lambda x: x[1])

    if results:
        st.success("Recommended Colleges:")
        for college, cutoff in results[:10]:
            st.write(f"{college} → Expected cutoff: {cutoff}")
    else:
        st.error("No colleges found for this rank.")
