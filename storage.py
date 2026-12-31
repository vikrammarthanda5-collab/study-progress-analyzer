
import csv
from pathlib import Path

FILE_PATH = Path("data/study_sessions.csv")

FIELDNAMES = [
    "session_id",
    "date",
    "subject",
    "topic",
    "hours"
]

def save_study_session(session):

    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    file_exists = FILE_PATH.exists()

    with open(FILE_PATH, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        if not file_exists or FILE_PATH.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(session)

    return "Study session saved successfully!"


def load_study_sessions():

    if not FILE_PATH.exists():
        return []

    study_sessions = []

    with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["session_id"] = int(row["session_id"])
            row["hours"] = float(row["hours"])

            study_sessions.append(row)

    return study_sessions
