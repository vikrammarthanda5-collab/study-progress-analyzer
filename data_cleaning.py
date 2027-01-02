
import pandas as pd
from pathlib import Path


def clean_study_data():

    # Step 1: Load original data
    data = pd.read_csv("data/study_sessions.csv")

    print("\n===== ORIGINAL DATA =====")
    print(data)

    # Step 2: Remove completely duplicated rows
    data = data.drop_duplicates()

    # Step 3: Remove unnecessary spaces from text columns
    text_columns = ["subject", "topic"]

    for column in text_columns:
        data[column] = data[column].str.strip()

    # Step 4: Convert empty text fields into missing values
    data = data.replace("", pd.NA)

    # Step 5: Remove records missing essential information
    data = data.dropna(
        subset=["session_id", "date", "subject", "topic", "hours"]
    )

    # Step 6: Convert hours into numeric values
    data["hours"] = pd.to_numeric(
        data["hours"], errors="coerce"
    )

    # Step 7: Remove invalid study hours
    data = data.dropna(subset=["hours"])
    data = data[data["hours"] > 0]

    # Step 8: Remove duplicate session IDs
    data = data.drop_duplicates(subset=["session_id"])

    # Step 9: Save cleaned data
    output_folder = Path("cleaned_data")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / "study_sessions_cleaned.csv"

    data.to_csv(output_path, index=False)

    print("\n===== CLEANED DATA =====")
    print(data)

    print("\n===== CLEANING SUMMARY =====")
    print("Original records:", len(pd.read_csv("data/study_sessions.csv")))
    print("Cleaned records:", len(data))
    print("Removed records:", len(pd.read_csv("data/study_sessions.csv")) - len(data))

    print("\nCleaned data saved successfully!")



def clean_quiz_data():

    # Step 1: Load quiz data
    data = pd.read_csv("data/quiz_scores.csv")

    print("\n===== ORIGINAL QUIZ DATA =====")
    print(data)

    # Step 2: Remove completely duplicated rows
    data = data.drop_duplicates()

    # Step 3: Clean text columns
    text_columns = ["subject", "topic"]

    for column in text_columns:
        data[column] = data[column].str.strip()

    # Step 4: Convert empty strings into missing values
    data = data.replace("", pd.NA)

    # Step 5: Convert numeric columns
    numeric_columns = [
        "quiz_id",
        "score",
        "total_marks",
        "percentage"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    # Step 6: Validate dates
    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    # Step 7: Remove records with missing essential values
    data = data.dropna(
        subset=[
            "quiz_id",
            "date",
            "subject",
            "topic",
            "score",
            "total_marks"
        ]
    )

    # Step 8: Remove invalid quiz scores
    data = data[
        (data["score"] >= 0) &
        (data["total_marks"] > 0) &
        (data["score"] <= data["total_marks"])
    ]

    # Step 9: Remove duplicate quiz IDs
    data = data.drop_duplicates(subset=["quiz_id"])

    # Step 10: Recalculate percentage
    data["percentage"] = (
        data["score"] / data["total_marks"]
    ) * 100

    data["percentage"] = data["percentage"].round(2)

    # Step 11: Save cleaned data
    output_folder = Path("cleaned_data")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / "quiz_scores_cleaned.csv"

    data["date"] = data["date"].dt.strftime("%Y-%m-%d")

    data.to_csv(output_path, index=False)

    print("\n===== CLEANED QUIZ DATA =====")
    print(data)

    print("\n===== CLEANING SUMMARY =====")
    print("Cleaned records:", len(data))

    print("\nCleaned quiz data saved successfully!")


if __name__ == "__main__":
    clean_study_data()
    clean_quiz_data()
