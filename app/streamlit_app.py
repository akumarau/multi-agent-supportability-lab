import json

import streamlit as st

from supportgraph.factory import default_router
from supportgraph.schemas import GitHubIssue
from supportgraph.workflow import SupportabilityWorkflow, run_baseline

st.set_page_config(page_title="SupportGraph", page_icon="🔎", layout="wide")
st.title("SupportGraph")
st.caption("Offline-first multi-agent supportability analysis lab")

mode = st.radio("Analysis mode", ["Multi-agent", "Single-model baseline"], horizontal=True)
title = st.text_input("Issue title", "Application crashes after monitor reconnect")
body = st.text_area("Issue body", "Version 1.0. Steps: reconnect monitor. Logs are available.")
if st.button("Analyse", type="primary"):
    issue = GitHubIssue(repository="demo/public", number=1, title=title, body=body)
    router = default_router()
    report = (
        SupportabilityWorkflow(router).run(issue)
        if mode == "Multi-agent"
        else run_baseline(issue, router)
    )
    st.subheader(report.executive_summary)
    left, right = st.columns(2)
    left.metric("Category", report.category.value)
    right.metric("Confidence", f"{report.confidence:.0%}")
    st.json(json.loads(report.model_dump_json()))
