
import pandas as pd


def analyze_study_data():

    data = pd.read_csv(
        "cleaned_data/study_sessions_cleaned.csv"
    )

    if data.empty:
        print("No study data available.")
        return

    hours = data["hours"]

    print("\n===== STUDY STATISTICS =====")
    print("Total study sessions:", len(data))
    print("Total study hours:", hours.sum())
    print("Average study hours:", round(hours.mean(), 2))
    print("Median study hours:", hours.median())
    print("Mode of study hours:", hours.mode().tolist())
    print("Standard deviation:", round(hours.std(), 2))


def analyze_quiz_data():

    data = pd.read_csv(
        "cleaned_data/quiz_scores_cleaned.csv"
    )

    if data.empty:
        print("No quiz data available.")
        return

    percentages = data["percentage"]

    print("\n===== QUIZ STATISTICS =====")
    print("Total quizzes:", len(data))
    print("Average percentage:", round(percentages.mean(), 2))
    print("Median percentage:", percentages.median())
    print("Mode of percentages:", percentages.mode().tolist())
    print("Standard deviation:", round(percentages.std(), 2))


if __name__ == "__main__":
    analyze_study_data()
    analyze_quiz_data()
