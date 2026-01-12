import sys
import os

# --------------------------------------------------
# Make src/ importable
# --------------------------------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_DIR = os.path.join(ROOT_DIR, "src")

if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

# --------------------------------------------------
# Now imports work
# --------------------------------------------------
import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

from run_pipeline import run_pipeline
from graph.build_graph import build_similarity_graph
from graph.community_detection import detect_communities

# --------------------------------------------------
# UI CONFIG
# --------------------------------------------------
st.set_page_config(page_title="Exam Integrity Monitor", layout="wide")

st.title("🛡 Exam Integrity Monitoring System")

st.markdown("""
A multi-layer AI system for detecting individual anomalies,
coordinated cheating, behavior drift, and decision uncertainty.
""")

# --------------------------------------------------
# CONTROLS
# --------------------------------------------------
st.sidebar.header("Controls")

if st.sidebar.button("Run Integrity Analysis"):
    with st.spinner("Running full pipeline..."):
        decision_df = run_pipeline()

    st.success("Analysis completed")

    # --------------------------------------------------
    # METRICS
    # --------------------------------------------------
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(decision_df))
    col2.metric("Under Review", (decision_df.decision == "REVIEW").sum())
    col3.metric("Safe", (decision_df.decision == "SAFE").sum())

    # --------------------------------------------------
    # DECISION TABLE
    # --------------------------------------------------
    st.subheader("📋 Student Decisions")

    st.dataframe(
        decision_df.sort_values(
            ["decision", "collusion_score", "individual_risk"],
            ascending=False
        ),
        use_container_width=True
    )

    # --------------------------------------------------
    # CHEATING NETWORK
    # --------------------------------------------------
    st.subheader("🧠 Cheating Network")

    df = pd.read_csv("data/raw/exam_attempts.csv")
    G = build_similarity_graph(df)
    communities = detect_communities(G)

    if communities:
        fig, ax = plt.subplots(figsize=(8, 6))
        pos = nx.spring_layout(G, seed=42)

        nx.draw(
            G,
            pos,
            ax=ax,
            node_size=40,
            node_color="lightgray",
            edge_color="gray"
        )

        for group in communities:
            nx.draw_networkx_nodes(
                G,
                pos,
                nodelist=group,
                node_color="red",
                node_size=80,
                ax=ax
            )

        st.pyplot(fig)
    else:
        st.info("No collusion groups detected")
