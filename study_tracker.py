
study_sessions = []


def validate_session(date, subject, topic, hours):
    if not subject.strip():
        return False, "Subject cannot be empty."

    if not topic.strip():
        return False, "Topic cannot be empty."

    try:
        hours = float(hours)
    except ValueError:
        return False, "Study hours must be a number."

    if hours <= 0:
        return False, "Study hours must be greater than zero."

    from datetime import datetime

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return False, "Invalid date. Use YYYY-MM-DD format."

    return True, hours


def add_study_session(date, subject, topic, hours):
    global study_sessions

    is_valid, result = validate_session(
        date, subject, topic, hours
    )

    if not is_valid:
        print(result)
        return

    session_id = len(study_sessions) + 1


    session = {
        "session_id": session_id,
        "date": date,
        "subject": subject.strip(),
        "topic": topic.strip(),
        "hours": result
    }

    study_sessions.append(session)

    print("Study session added successfully!")


def view_study_sessions():
    if not study_sessions:
        print("No study sessions available.")
        return

    for session in study_sessions:
        print("-----------------------------")
        print(f"Session ID: {session['session_id']}")
        print(f"Date: {session['date']}")
        print(f"Subject: {session['subject']}")
        print(f"Topic: {session['topic']}")
        print(f"Hours: {session['hours']}")


add_study_session("2026-12-29", "Mathematics", "Probability", 2.5)

add_study_session("2026-12-30", "Python", "Dictionaries", 1.5)

add_study_session("2026-12-31", "Mathematics", "Calculus", -3)

view_study_sessions()