
from datetime import datetime
from storage import load_quiz_scores, save_quiz_score


def validate_quiz(date, subject, topic, score, total_marks):

    # Validate subject
    if not subject.strip():
        return False, "Subject cannot be empty."

    # Validate topic
    if not topic.strip():
        return False, "Topic cannot be empty."

    # Validate score
    try:
        score = float(score)
    except ValueError:
        return False, "Score must be a number."

    if score < 0:
        return False, "Score cannot be negative."

    # Validate total marks
    try:
        total_marks = float(total_marks)
    except ValueError:
        return False, "Total marks must be a number."

    if total_marks <= 0:
        return False, "Total marks must be greater than zero."

    # Validate score against total marks
    if score > total_marks:
        return False, "Score cannot exceed total marks."

    # Validate date
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return False, "Invalid date. Use YYYY-MM-DD format."

    return True, (score, total_marks)


def add_quiz_score(date, subject, topic, score, total_marks):

    is_valid, result = validate_quiz(
        date, subject, topic, score, total_marks
    )

    if not is_valid:
        print(result)
        return

    score, total_marks = result

    # Generate unique quiz ID
    quiz_scores = load_quiz_scores()

    if not quiz_scores:
        quiz_id = 1
    else:
        quiz_id = max(
            quiz["quiz_id"] for quiz in quiz_scores
        ) + 1

    # Calculate percentage
    percentage = (score / total_marks) * 100

    # Create quiz dictionary
    quiz = {
        "quiz_id": quiz_id,
        "date": date,
        "subject": subject.strip(),
        "topic": topic.strip(),
        "score": score,
        "total_marks": total_marks,
        "percentage": round(percentage, 2)
    }

    # Save quiz permanently
    save_quiz_score(quiz)

    print("Quiz score added successfully!")


def view_quiz_scores():

    quiz_scores = load_quiz_scores()

    if not quiz_scores:
        print("No quiz scores available.")
        return

    for quiz in quiz_scores:
        print("-----------------------------")
        print(f"Quiz ID: {quiz['quiz_id']}")
        print(f"Date: {quiz['date']}")
        print(f"Subject: {quiz['subject']}")
        print(f"Topic: {quiz['topic']}")
        print(f"Score: {quiz['score']}")
        print(f"Total Marks: {quiz['total_marks']}")
        print(f"Percentage: {quiz['percentage']}%")
