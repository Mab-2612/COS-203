def get_student_data():
    """Collects student name and a list of scores."""
    name = input("Enter student name: ")
    score_input = input("Enter scores separated by spaces: ")
    scores = [float(s) for s in score_input.split()]
    return name, scores

def calculate_average(scores):
    """Calculates the mean and determines the letter grade."""
    if not scores:
        return 0, "N/A"
    
    avg = sum(scores) / len(scores)
    
    if avg >= 90:
        grade = 'A'
    elif avg >= 80:
        grade = 'B'
    elif avg >= 70:
        grade = 'C'
    elif avg >= 60:
        grade = 'D'
    else:
        grade = 'F'
        
    return avg, grade

def display_results(name, average, grade):
    """Prints the formatted final report."""
    print("\n--- Student Report ---")
    print(f"Name:    {name}")
    print(f"Average: {average:.2f}")
    print(f"Grade:   {grade}")
    print("----------------------")

if __name__ == "__main__":
    student_name, student_scores = get_student_data()
    
    avg_score, letter_grade = calculate_average(student_scores)
    
    display_results(student_name, avg_score, letter_grade)