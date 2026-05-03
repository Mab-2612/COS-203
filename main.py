from input_module import get_student_data
from logic_module import calculate_average
from output_module import display_results

def main():
    name, scores = get_student_data()
    
    avg, grade = calculate_average(scores)
    
    display_results(name, avg, grade)

if __name__ == "__main__":
    main()