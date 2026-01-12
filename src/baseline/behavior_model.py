import pandas as pd

class BehaviorBaseline:
    def __init__(self, df):
        self.df = df

    def compute_baseline(self):
        baseline = {}

        baseline["avg_time"] = self.df["time_spent_seconds"].mean()
        baseline["avg_accuracy"] = self.df["is_correct"].mean()

        baseline["time_by_difficulty"] = (
            self.df.groupby("question_difficulty")["time_spent_seconds"].mean()
        )

        return baseline
