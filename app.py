import streamlit as st
import os
import struct
from collections import Counter
import pandas as pd
import plotly.express as px

st.title("LILA Player Journey - Final Dashboard")

all_values = []

count = 0

for root, dirs, files in os.walk("data"):
    for file in files:
        if file.endswith(".nakama-0"):
            path = os.path.join(root, file)

            with open(path, "rb") as f:
                data = f.read(128)

                for i in range(0, len(data)-4, 4):
                    val = struct.unpack("<I", data[i:i+4])[0]
                    all_values.append(val)

            count += 1
            if count > 100:
                break

freq = Counter(all_values)

df = pd.DataFrame(freq.items(), columns=["event_id", "count"])
df = df.sort_values(by="count", ascending=False)

st.subheader("Top Events Table")
st.dataframe(df.head(20))
st.subheader("Event Insight Layer")

top_event = df.iloc[0]

st.write("Most dominant event_id:")
st.write(int(top_event["event_id"]))

st.write("Interpretation:")
st.write("This is the primary player activity event (highest frequency behavior in dataset)")


st.subheader("Event Distribution Chart")

fig = px.bar(
    df.head(15),
    x="event_id",
    y="count",
    title="Most Frequent Player Events"
)

st.plotly_chart(fig)