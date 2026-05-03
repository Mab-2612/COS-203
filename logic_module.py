def calculate_average(scores):
    if not scores:
        return 0, "N/A"
    
    avg = sum(scores) / len(scores)
    
    if avg >= 90: grade = 'A'
    elif avg >= 80: grade = 'B'
    elif avg >= 70: grade = 'C'
    elif avg >= 60: grade = 'D'
    else: grade = 'F'
        
    return avg, grade