import pandas as pd

from graph.build_graph import build_similarity_graph
from graph.community_detection import detect_communities
from graph.collusion_score import compute_collusion_scores


def clean(obj):
    if isinstance(obj, list):
        return [clean(x) for x in obj]
    if isinstance(obj, tuple):
        return tuple(clean(x) for x in obj)
    if hasattr(obj, "item"):
        return obj.item()
    return obj


if __name__ == "__main__":
    df = pd.read_csv("data/raw/exam_attempts.csv")

    G = build_similarity_graph(df)
    communities = detect_communities(G)
    scores = compute_collusion_scores(G, communities)

    print("\nDetected cheating groups:")
    print(clean(communities))

    print("\nTop collusion scores:")
    print(
        clean(
            sorted(scores.items(), key=lambda x: x[1], reverse=True)[:10]
        )
    )
