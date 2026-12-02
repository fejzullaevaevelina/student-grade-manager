def calculate_average(scores):
    total = sum(scores)
    count = len(scores)
    return total / count

def calculate_median(scores):
    sorted_scores = sorted(scores)
    count = len(sorted_scores)
    mid = count // 2
    if count % 2 == 0:
        return (sorted_scores[mid - 1] + sorted_scores[mid]) / 2
    else:
        return sorted_scores[mid]

def calculate_mode(scores):
    from collections import Counter
    score_counts = Counter(scores)
    max_count = max(score_counts.values())
    mode = [score for score, count in score_counts.items() if count == max_count]
    return mode

def calculate_variance(scores):
    mean = calculate_average(scores)
    variance = sum((x - mean) ** 2 for x in scores) / len(scores)
    return variance
