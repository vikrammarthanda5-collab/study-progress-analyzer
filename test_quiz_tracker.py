
from quiz_tracker import add_quiz_score, view_quiz_scores

add_quiz_score(
    "2027-01-02",
    "Mathematics",
    "Probability",
    15,
    20
)

add_quiz_score(
    "2027-01-02",
    "Python",
    "Functions",
    8,
    10
)

# Invalid test
add_quiz_score(
    "2027-01-02",
    "Mathematics",
    "Calculus",
    25,
    20
)

print("\nVIEWING QUIZ SCORES:\n")

view_quiz_scores()
