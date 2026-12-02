def calculate_average(scores):
    if not scores:
        return 0
    total = sum(scores)
    count = len(scores)
    return total / count

def get_highest_grade(grades):
    if not grades:
        return 0
    return max(grades)

def is_valid_grade(grade):
    return isinstance(grade, int) and 0 <= grade <= 100

def get_status(grade):
    if is_valid_grade(grade):
        return "Passed" if grade >= 60 else "Failed"
    return "Invalid Grade"
