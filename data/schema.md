# Exam Attempt Schema

Each row represents a student answering one question in an online exam.

## Fields

- attempt_id: Unique attempt identifier
- student_id: Student identifier
- exam_id: Exam identifier
- question_id: Question identifier
- time_spent_seconds: Time spent on the question
- answer_selected: Option chosen by student
- correct_answer: Ground truth answer
- is_correct: Boolean correctness
- question_difficulty: Difficulty score (0–1)
- timestamp: When the question was answered
