from study_tracker import add_study_session, view_study_sessions
from quiz_tracker import add_quiz_score, view_quiz_scores


def main():

    while True:

        print("\n===== STUDY PROGRESS ANALYZER =====")
        print("1. Add Study Session")
        print("2. View Study Sessions")
        print("3. Add Quiz Score")
        print("4. View Quiz Scores")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            date = input("Enter date (YYYY-MM-DD): ")
            subject = input("Enter subject: ")
            topic = input("Enter topic: ")
            hours = input("Enter study hours: ")

            add_study_session(date, subject, topic, hours)

        elif choice == "2":

            view_study_sessions()

        elif choice == "3":

            date = input("Enter date (YYYY-MM-DD): ")
            subject = input("Enter subject: ")
            topic = input("Enter topic: ")
            score = input("Enter score: ")
            total_marks = input("Enter total marks: ")

            add_quiz_score(date, subject, topic, score, total_marks)

        elif choice == "4":

            view_quiz_scores()

        elif choice == "5":

            print("Exiting Study Progress Analyzer. Goodbye!")
            break

        else:

            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()