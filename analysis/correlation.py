
import pandas as pd


def analyze_correlation():

    # Step 1: Load cleaned datasets
    study_data = pd.read_csv(
        "cleaned_data/study_sessions_cleaned.csv"
    )

    quiz_data = pd.read_csv(
        "cleaned_data/quiz_scores_cleaned.csv"
    )

    # Step 2: Calculate total study hours per topic
    study_summary = study_data.groupby(
        ["subject", "topic"]
    )["hours"].sum().reset_index()

    # Step 3: Calculate average quiz percentage per topic
    quiz_summary = quiz_data.groupby(
        ["subject", "topic"]
    )["percentage"].mean().reset_index()

    # Step 4: Match study and quiz data
    combined_data = pd.merge(
        study_summary,
        quiz_summary,
        on=["subject", "topic"],
        how="inner"
    )

    print("\n===== MATCHED STUDY AND QUIZ DATA =====")
    print(combined_data)

    # Step 5: Check whether enough data exists
    if len(combined_data) < 2:
        print("\nNot enough matched topics for correlation.")
        return

    # Step 6: Calculate correlation
    correlation = combined_data["hours"].corr(
        combined_data["percentage"]
    )

    if pd.isna(correlation):
        print("\nCorrelation cannot be calculated.")
        print("Both variables need some variation.")
        return

    print("\n===== CORRELATION RESULT =====")
    print("Correlation coefficient:", round(correlation, 3))

    if correlation > 0:
        print("Positive correlation.")
    elif correlation < 0:
        print("Negative correlation.")
    else:
        print("No linear correlation.")


if __name__ == "__main__":
    analyze_correlation()
