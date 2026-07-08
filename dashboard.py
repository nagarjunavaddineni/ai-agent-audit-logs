import json
import os

import pandas as pd
import streamlit as st


LOG_FILE = "logs/audit_logs.jsonl"


st.title(
    "AI Agent Audit Dashboard"
)


if not os.path.exists(LOG_FILE):

    st.warning(
        "No audit logs found. Run the agent first."
    )

    st.stop()


logs = []


with open(
    LOG_FILE,
    "r",
    encoding="utf-8"
) as file:

    for line in file:

        logs.append(
            json.loads(line)
        )


df = pd.DataFrame(logs)


st.subheader("Audit Events")

st.dataframe(df)


st.subheader("Event Counts")

event_counts = df[
    "event_type"
].value_counts()

st.bar_chart(event_counts)


st.subheader("Trace Search")

trace_ids = df[
    "trace_id"
].unique()

selected_trace = st.selectbox(
    "Select Trace ID",
    trace_ids
)


trace_data = df[
    df["trace_id"] == selected_trace
]


st.dataframe(trace_data)