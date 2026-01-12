import random
import pandas as pd
from datetime import datetime, timedelta

def generate_exam_data(num_students=200, num_questions=50):
    rows = []
    attempt_id = 0

    for student_id in range(num_students):
        cheating = random.random() < 0.1  # 10% cheaters

        for q in range(num_questions):
            attempt_id += 1
            difficulty = random.uniform(0.2, 0.9)

            if cheating:
                time_spent = random.randint(5, 15)
                is_correct = random.random() < 0.9
            else:
                time_spent = random.randint(20, 90)
                is_correct = random.random() < (1 - difficulty)

            rows.append({
                "attempt_id": attempt_id,
                "student_id": student_id,
                "exam_id": 1,
                "question_id": q,
                "time_spent_seconds": time_spent,
                "question_difficulty": difficulty,
                "is_correct": is_correct,
                "timestamp": datetime.now() + timedelta(seconds=attempt_id)
            })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_exam_data()
    df.to_csv("data/exam_attempts.csv", index=False)
