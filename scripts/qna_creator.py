import json
import os

with open(r"C:\Users\shash\Downloads\AI_ML_Engineer_Tech_Test_Package\AI_ML_Engineer_Tech_Test_Package 2\data\ipl_data\Indian_Premier_League_2022-03-26\bowling_stats\bowling_top_wicket_takers.json", "r", encoding="utf-8") as f:
    raw = json.load(f)

stats = raw["response"]["stats"]

qna = []

for item in stats:
    player = item["player"]["title"]
    wickets = item["wickets"]
    team = item["team"]["title"]

    qna.append({
        "question": f"How many wickets did {player} take in IPL 2022?",
        "answer": f"{player} took {wickets} wickets for {team} in IPL 2022."
    })

    qna.append({
        "question": f"Which team did {player} play for in IPL 2022?",
        "answer": f"{player} played for {team} in IPL 2022."
    })

os.makedirs("data", exist_ok=True)
with open("data/ipl_qna_dataset.json", "w", encoding="utf-8") as f:
    json.dump(qna, f, indent=2)

print("Generated Q&A:", len(qna))
print("Saved to data/ipl_qna_dataset.json")
