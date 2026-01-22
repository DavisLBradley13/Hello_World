import score_analyzer_functions_bradley

num_of_scores = int(input("How many students are in the class. "))

for i in range(num_of_scores):
    names = input("What is the students name. ")
    numberGrade = int(input("Enter the students number grade. "))
    letterGrade = score_analyzer_functions_bradley.score_analyzer(numberGrade)
    print(score_analyzer_functions_bradley.studentRecords(names,numberGrade,letterGrade))