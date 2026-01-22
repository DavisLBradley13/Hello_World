
def score_analyzer(numberGrade):
    if numberGrade>=90:
        return "A"
#uses if 90 or more to be an A

    elif numberGrade>=80:
        return "B"
#uses elif 80 or more to be a B

    elif numberGrade>=70:
        return "C"
#uses elif 70 or more to be a C

    else:
        return "F"
#uses else <70 to give a F

def studentRecords(names,numberGrade,letterGrade):
    values = [names,numberGrade,letterGrade]
    return values