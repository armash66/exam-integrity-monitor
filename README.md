🛡 Exam Integrity Monitor

An AI system for detecting individual and coordinated exam cheating with uncertainty & drift awareness

🚀 What This Project Is

This is not a single ML model.

It is a multi-layer AI decision system designed to monitor online exams and detect:

Individual cheating behavior

Coordinated cheating rings

Changing cheating strategies over time

Situations where the AI itself is uncertain

Instead of blindly accusing students, the system makes defensible, explainable decisions.

🧠 Why This Is Different From Typical ML Projects

Most ML projects:

Train a model

Output a score

Stop

This system asks deeper questions:

Is this behavior abnormal compared to others?

Are multiple students coordinating?

Has cheating behavior changed since last exam?

Is the model confident enough to act?

As a result, the system outputs SAFE / REVIEW / ABSTAIN, not just a number.

🧊 Iceberg Architecture (Depth-Based Design)

Surface layer

Statistical anomaly detection

Isolation Forest–based individual risk scoring

Mid layer

Graph-based collusion detection

Community detection on student similarity graphs

Deep layer

Distribution drift detection (PSI, Wasserstein)

Concept drift detection on risk meaning

Model uncertainty & abstention logic

Decision layer

Combines all signals into a single, explainable decision

Automatically downgrades accusations under drift

🔍 Core Capabilities

Detects coordinated cheating rings using graph intelligence

Identifies evolving cheating strategies via drift detection

Avoids false accusations using uncertainty-aware decisions

Produces human-readable explanations for every decision

🧪 How to Run
python src/run_pipeline.py


For UI dashboard:

streamlit run ui/app.py

📊 Outputs

For each student:

Individual risk score

Collusion score

System decision (SAFE / REVIEW / ABSTAIN)

Explanation for decision

⚠️ Design Philosophy

This system is intentionally conservative.

When cheating behavior changes, it prefers:

“Send for human review”
over
“Automatically accuse”

This mirrors real-world integrity and fraud systems.

🏁 Why This Matters

This project demonstrates:

AI system design (not just modeling)

Handling uncertainty in real deployments

Graph-based reasoning

ML observability and failure awareness

It reflects how AI is built in practice, not how it’s shown in tutorials.