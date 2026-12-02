def calculate_average(scores):
    if not scores:
        return 0
    total = sum(scores)
    count = len(scores)
    return total / count
