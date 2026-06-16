



def calculate_average(scores):
    valid_scores = []

    for score in scores:
        if isinstance(score, (int, float)):
            valid_scores.append(score)

    avg = sum(valid_scores) / len(valid_scores)

    if avg >= 8.0:
        rank = "Giỏi"
    elif avg >= 6.5:
        rank = "Khá"
    elif avg >= 5.0:
        rank = "Trung bình"
    else:
        rank = "Yếu"
        
    return avg, rank