import os
from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

LOG_FOLDER = "study_logs"

# Create logs folder
os.makedirs(LOG_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return "Ace Study Logger Running 🚀"


# Log Study
@app.route("/log-study", methods=["POST"])
def log_study():

    data = request.json

    subject = data.get("subject")
    topic = data.get("topic", "")
    minutes = data.get("minutes")

    if not subject or not minutes:
        return jsonify({"error": "Missing fields"}), 400

    now = datetime.now()

    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")

    filename = f"{date_str}.txt"
    filepath = os.path.join(LOG_FOLDER, filename)

    log_line = f"[{time_str}] {subject} - {topic} - {minutes} min\n"

    with open(filepath, "a", encoding="utf-8") as f:
        f.write(log_line)

    return jsonify({
        "status": "logged",
        "file": filename
    })


# Get Monthly Summary
@app.route("/get-summary")
def get_summary():

    total = 0
    entries = []

    for file in sorted(os.listdir(LOG_FOLDER)):

        if not file.endswith(".txt"):
            continue

        path = os.path.join(LOG_FOLDER, file)

        with open(path, "r", encoding="utf-8") as f:

            lines = f.readlines()

            for line in lines:
                try:
                    mins = int(line.split("-")[-1].replace("min", "").strip())
                    total += mins
                    entries.append(line.strip())
                except:
                    pass

    return jsonify({
        "total_minutes": total,
        "all_logs": entries
    })


if __name__ == "__main__":
    app.run()
