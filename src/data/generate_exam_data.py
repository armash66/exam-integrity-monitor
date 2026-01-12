import random
import pandas as pd
from datetime import datetime, timedelta
import numpy as np
import os

random.seed(42)
np.random.seed(42)

def generate_exam_data(
    num_students=300,
    num_questions=40,
    cheating_ratio=0.1,
    group_cheating_ratio=0.05
):
    rows = []
    attempt_id = 0

    students = list(range(num_students))
    individual_cheaters = set(random.sample(
        students, int(num_students * cheating_ratio)
    ))

    remaining = list(set(students) - individual_cheaters)
    group_cheaters = set(random.sample(
        remaining, int(num_students * group_cheating_ratio)
    ))

    shared_answers = {
        q: random.randint(1, 4) for q in range(num_questions)
    }

    base_time = datetime.now()

    for student_id in students:
        is_individual_cheater = student_id in individual_cheaters
        is_group_cheater = student_id in group_cheaters

        for q in range(num_questions):
            attempt_id += 1
            difficulty = round(random.uniform(0.2, 0.9), 2)

            # --- TIME BEHAVIOR ---
            if is_individual_cheater or is_group_cheater:
                time_spent = random.randint(5, 15)
            else:
                time_spent = random.randint(25, 90)

            # --- ANSWER BEHAVIOR ---
            if is_group_cheater:
                answer = shared_answers[q]
                is_correct = random.random() < 0.9
            elif is_individual_cheater:
                answer = random.randint(1, 4)
                is_correct = random.random() < 0.9
            else:
                answer = random.randint(1, 4)
                is_correct = random.random() < (1 - difficulty)

            rows.append({
                "attempt_id": attempt_id,
                "student_id": student_id,
                "exam_id": 1,
                "question_id": q,
                "time_spent_seconds": time_spent,
                "answer_selected": answer,
                "is_correct": int(is_correct),
                "question_difficulty": difficulty,
                "timestamp": base_time + timedelta(seconds=attempt_id)
            })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    output_dir = "data/raw"
    os.makedirs(output_dir, exist_ok=True)

    df = generate_exam_data()
    df.to_csv(os.path.join(output_dir, "exam_attempts.csv"), index=False)

    print("Exam data generated:", df.shape)

