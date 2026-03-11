    # main.py
import grades

# Student Identity Configuration
LAST_NAME = "Duat"
STUDENT_ID = "TUPM-25-0204"

# Extract numeric part of STUDENT_ID if a digit
SEED_DIGIT = int(STUDENT_ID[-1])
ID_SUM = sum(int(d) for d in STUDENT_ID if d.isdigit())
NAME_LENGTH = len(LAST_NAME)

# Generate student-unique scores
scores = [
    SEED_DIGIT *
    ID_SUM % 100,
    (NAME_LENGTH % 7)
]

# Compute average
average = grades.compute_average(scores)

# Assign grade
grade = grades.assign_grade(average)

# Generate remark
remark = grades.generate_remark(grade)

print(f"Student: {LAST_NAME}")
print(f"Student ID: {STUDENT_ID}")
print(f"Generated Scores: {scores}")
print(f"Average: {round(average,2)}")
print(f"Grade: {grade}")
print(f"Remark: {remark}")
print("=" * 40)