def get_int(prompt):
    while True:
        try:
            x = int(input(prompt))
        except ValueError:
            print("score is not integer")
        else:
            break

    return x

def get_grade():
    while True:
        score = get_int("score: ")
        if 0 <= score <= 100:
            return score
        else:
            print("Score must be between 0 and 100")

def score_finder(score):
    if score >= 90:
        return "A"
    elif 70 <= score <=89:
        return "B"   
    elif 50 <= score <= 69:
        return "C"
    else:
        return "F"

def avg_finder():
    sum_avg = 0
    for name in grades:
        sum_avg += grades[name] 

    if len(grades) >= 1: #if grades = same thing
        return sum_avg / len(grades)
    else:
        print("No grades entered.")
        return None

      
grades = {}
while True:
    name = input("name: ").strip()
    if name.strip().lower() == "done":
        break
    score = get_grade()
    grades[name] = score 


for name in grades:
    print(f'{name}: {grades[name]} -> {score_finder(grades[name])}')

test = avg_finder()
if test is not None:
    print(f'average: {test}')
 
