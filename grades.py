def calculate_average(scores):
    if not scores:
        return 0
    total = sum(scores)
    count = len(scores)
    return total / count

def calculate_median(scores):
    if not scores:
        return 0
    sorted_scores = sorted(scores)
    count = len(sorted_scores)
    mid = count // 2
    if count % 2 == 0:
        return (sorted_scores[mid - 1] + sorted_scores[mid]) / 2
    else:
        return sorted_scores[mid]

def calculate_mode(scores):
    if not scores:
        return []
    from collections import Counter
    score_counts = Counter(scores)
    max_count = max(score_counts.values())
    mode = [score for score, count in score_counts.items() if count == max_count]
    return mode

def calculate_variance(scores):
    if not scores:
        return 0
    mean = calculate_average(scores)
    variance = sum((x - mean) ** 2 for x in scores) / len(scores)
    return variance

def calculate_standard_deviation(scores):
    if not scores:
        return 0
    variance = calculate_variance(scores)
    return variance ** 0.5

def get_highest_grade(grades):
    if not grades:
        return 0
    return max(grades)

def is_valid_grade(grade):
    if not isinstance(grade, int):
        return False
    if grade < 0 or grade > 100:
        return False
    return True

def get_status(grade):
    if not is_valid_grade(grade):
        return "Invalid grade"
    elif grade >= 90:
        return "Excellent"
    elif grade >= 80:
        return "Good"
    elif grade >= 70:
        return "Average"
    elif grade >= 60:
        return "Pass"
    else:
        return "Failed"
