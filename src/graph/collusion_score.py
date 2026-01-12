def compute_collusion_scores(G, communities):
    scores = {}

    for group in communities:
        for student in group:
            student = int(student)
            scores[student] = scores.get(student, 0) + len(group)

    return scores
