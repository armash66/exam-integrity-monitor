import pandas as pd

class BehaviorBaseline:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def overall_stats(self):
        return {
            "avg_time_per_question": self.df["time_spent_seconds"].mean(),
            "median_time": self.df["time_spent_seconds"].median(),
            "overall_accuracy": self.df["is_correct"].mean()
        }

    def difficulty_analysis(self):
        return (
            self.df
            .groupby("question_difficulty")
            .agg(
                avg_time=("time_spent_seconds", "mean"),
                accuracy=("is_correct", "mean")
            )
            .reset_index()
        )

    def student_behavior_profile(self):
        return (
            self.df
            .groupby("student_id")
            .agg(
                avg_time=("time_spent_seconds", "mean"),
                accuracy=("is_correct", "mean"),
                questions_attempted=("question_id", "count")
            )
            .reset_index()
        )


if __name__ == "__main__":
    df = pd.read_csv("data/raw/exam_attempts.csv")
    baseline = BehaviorBaseline(df)

    print("Overall Stats")
    print(baseline.overall_stats())

    print("\nDifficulty Analysis (head)")
    print(baseline.difficulty_analysis().head())

    print("\nStudent Behavior Profile (head)")
    print(baseline.student_behavior_profile().head())
