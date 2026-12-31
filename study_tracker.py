from storage import save_study_session, load_study_sessions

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

    is_valid, result = validate_session(
        date, subject, topic, hours
    )

    if not is_valid:
        print(result)
        return

    study_sessions = load_study_sessions()

    if not study_sessions:
        session_id = 1
    else:
        session_id = max(
            session["session_id"] for session in study_sessions
        ) + 1

    session = {
        "session_id": session_id,
        "date": date,
        "subject": subject.strip(),
        "topic": topic.strip(),
        "hours": result
    }

    save_study_session(session)

    print("Study session added successfully!")


def view_study_sessions():

    study_sessions = load_study_sessions()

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


