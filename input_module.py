def get_student_data():
    name = input("Enter student name: ")
    score_input = input("Enter scores separated by spaces: ")
    scores = [float(s) for s in score_input.split()]
    return name, scores