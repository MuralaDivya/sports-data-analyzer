import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sports Analytics", layout="wide")

st.title("🏆 Sports Statistics Data Analysis Dashboard")

# -------------------------------
# LOAD DATA
# -------------------------------
cricket = pd.read_csv("cricket.csv")
football = pd.read_csv("football_cleaned.csv")

football["Runs"] = 0
football["Wickets"] = 0

cricket["Goals"] = 0
cricket["Assists"] = 0

df = pd.concat([cricket, football], ignore_index=True)

# Performance Score
df["PerformanceScore"] = (
    df["Runs"] +
    df["Goals"] * 20 +
    df["Wickets"] * 25 +
    df["Assists"] * 10
)

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------
sport = st.sidebar.selectbox("Select Sport", ["Cricket", "Football"])
teams = st.sidebar.multiselect("Select Team", df[df["Sport"]==sport]["Team"].unique())

search = st.sidebar.text_input("🔍 Search Player")

# Filter data
sport_df = df[df["Sport"] == sport]

if teams:
    sport_df = sport_df[sport_df["Team"].isin(teams)]

if search:
    sport_df = sport_df[sport_df["Player"].str.contains(search, case=False)]

# -------------------------------
# KPI CARDS 🔥
# -------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Players", len(sport_df))

with col2:
    st.metric("Top Performance Score", int(sport_df["PerformanceScore"].max()))

with col3:
    if sport == "Cricket":
        st.metric("Top Runs", int(sport_df["Runs"].max()))
    else:
        st.metric("Top Goals", int(sport_df["Goals"].max()))

# -------------------------------
# DATA TABLE
# -------------------------------
st.subheader("📋 Filtered Data")
st.dataframe(sport_df)

# -------------------------------
# TOP PLAYERS
# -------------------------------
st.subheader("🏅 Top Players")

if sport == "Cricket":
    top10 = sport_df.sort_values(by="Runs", ascending=False).head(10)
    st.dataframe(top10[["Player", "Runs", "Wickets"]])
else:
    top10 = sport_df.sort_values(by="Goals", ascending=False).head(10)
    st.dataframe(top10[["Player", "Goals", "Assists"]])

# -------------------------------
# VISUALIZATIONS
# -------------------------------
st.subheader("📊 Visualizations")

col1, col2 = st.columns(2)

with col1:
    if sport == "Cricket":
        fig, ax = plt.subplots()
        sns.barplot(x="Runs", y="Player", data=top10, ax=ax)
        ax.set_title("Top Run Scorers")
        st.pyplot(fig)
    else:
        fig, ax = plt.subplots()
        sns.barplot(x="Goals", y="Player", data=top10, ax=ax)
        ax.set_title("Top Goal Scorers")
        st.pyplot(fig)

with col2:
    if sport == "Cricket":
        fig2, ax2 = plt.subplots()
        sns.barplot(x="Wickets", y="Player", data=top10, ax=ax2)
        ax2.set_title("Top Wicket Takers")
        st.pyplot(fig2)
    else:
        fig2, ax2 = plt.subplots()
        sns.barplot(x="Assists", y="Player", data=top10, ax=ax2)
        ax2.set_title("Top Assists")
        st.pyplot(fig2)

# -------------------------------
# CORRELATION HEATMAP 🔥
# -------------------------------
st.subheader("📈 Correlation Analysis")

numeric_df = sport_df.select_dtypes(include=['number'])

if not numeric_df.empty:
    fig3, ax3 = plt.subplots()
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax3)
    st.pyplot(fig3)