# Model Monitoring (Accuracy & Relevance)
This section outlines how to monitor and improve the accuracy and relevance of the cricket Q&A model in production.

Please describe your workflow here. Suggested topics:

**Evaluation Set**
Maintain a gold-standard evaluation dataset of manually curated cricket-related question-answer pairs. This includes questions on:
Player statistics (runs, wickets, teams)
Match results and tournament winners
Historical and recent IPL seasons
Update the set periodically by:
Adding questions for new seasons or players
Reviewing incorrect predictions and converting them into test cases
This keeps the data representative of real user queries.

**Metrics**
Track performance with these metrics:
Exact Match (EM): Verifies if the predicted answer exactly matches the reference.
ROUGE or Token-level F1: Measures partial overlap between prediction and reference.
Domain Accuracy: Manual checks for logical correctness in numerical/factual answers (e.g., wicket or run counts).
For this project, Exact Match and manual accuracy suffice.

**User Feedback**
Capture feedback via the API layer with thumbs-up/thumbs-down buttons or optional text comments. Store in logs or a database to:
Identify failure patterns
Collect new training examples
Inform model improvements

**Drift Detection**
Drift arises from new players, team changes, or tournament formats. Detect it by:
Monitoring rises in incorrect answer
Tracking unknown entities in queries
Comparing current vs. historical query distributions
Retraining with updated data resolves detected drift.

**Tooling**
Use these tools for monitoring and experimentation:
Hugging Face Hub: Model versioning and storage
MLflow or Weights & Biases (W&B): Experiment tracking and metrics
FastAPI/Uvicorn logs: Latency, usage patterns, and system errors
These provide full visibility into model performance and system health.
