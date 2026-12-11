grades = {"Ali": 85, "Ayşe": 92, "Mehmet": 47, "Zeynep": 68, "Can": 74}

def main():
    for name in grades:
        print(f'{name}: {grades[name]} -> {score_finder(grades[name])}')
    print(f'Average: {avg_finder()}')
    print(f'Failed: {f_finder()}')
    print(f'B or above: {count_b_or_above()}')

def count_b_or_above():
    countb = 0
    for name in grades:
        if score_finder(grades[name]) == "A" or score_finder(grades[name]) == "B":
            countb += 1
    return countb


def avg_finder():
    sum_avg = 0
    for name in grades:
        sum_avg += grades[name] 
    return sum_avg / len(grades)

def f_finder():
    counter = 0
    for name in grades:
        if score_finder(grades[name]) == "F":
            counter += 1
    return counter
    
def score_finder(score):
    if score >= 90:
        return "A"
    elif 70 <= score <=89:
        return "B"   
    elif 50 <= score <= 69:
        return "C"
    else:
        return "F"

    

main()