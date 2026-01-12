import pandas as pd
import networkx as nx

from .similarity_metrics import combined_similarity


def build_similarity_graph(df: pd.DataFrame, threshold=0.85):
    G = nx.Graph()

    students = df["student_id"].unique().tolist()

    # Add nodes
    for s in students:
        G.add_node(int(s))

    # Cache per-student data
    student_data = {
        int(s): df[df["student_id"] == s]
        for s in students
    }

    # Build similarity edges
    for i, s1 in enumerate(students):
        for s2 in students[i + 1:]:
            d1 = student_data[int(s1)]
            d2 = student_data[int(s2)]

            sim = combined_similarity(
                d1["answer_selected"].values,
                d2["answer_selected"].values,
                d1["time_spent_seconds"].values,
                d2["time_spent_seconds"].values,
            )

            if sim >= threshold:
                G.add_edge(int(s1), int(s2), weight=sim)

    return G
