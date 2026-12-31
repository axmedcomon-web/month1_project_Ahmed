# Name: Ahmed

PASS_MARK = 50
SUBJECTS = ("maths", "english", "science")

def average(marks):
    return round(sum(marks) / len(marks), 1)

def get_grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "E"

def is_valid_mark(text):
    text = text.strip()
    if not text.isdigit():
        return False
    value = int(text)
    return 0 <= value <= 100