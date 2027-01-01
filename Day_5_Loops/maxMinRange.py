student_scores = [150,142,185,120,171,184,149,24,59,68,199,78,665,89,86]

total_exam_score = sum(student_scores)
print(total_exam_score)

sum = 0 
for score in student_scores:
    sum += score
print(sum)


max_score = max(student_scores)
print(max_score)


###*******Max and min of a list without the built-in functions*********###
max = 0
for score in student_scores:
    if max < score:
        max = score
print(max)

min = student_scores[0]
for score in student_scores:
    if min > score:
        min = score
print(min)


###****************Range function with for loop***************###

total = 0
for number in range(1, 101):
    total += number

print(total)
    
