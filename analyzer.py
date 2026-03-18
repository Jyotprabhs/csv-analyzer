import csv

with open("students.csv", "r") as file:
    students = [] #empty list
    for row in csv.DictReader(file):
        students.append(row) #to add to a list use .append()
# print(students)

scores = []
for student in students:
    score = int(student["score"])
    scores.append(score)
# print(scores)

min_score = min(scores)
print (f"Min Score: {min_score}")

max_score = max(scores)
print (f"Max Score:{max_score}")

mean_score = round(sum(scores)/ len(scores), 2)
print (f"Mean Score: {mean_score}")

# student with highest and lowest scores

for student in students:
    name = student["name"]
    score= int (student["score"])
    if score == max_score:
        top_student = name
        top_score = score
    elif score == min_score:
        lowest_student = name
        lowest_score = score
# save file to output file

with open("output.txt", "w")as file:
    file.write("CSV Analysis Results\n")
    file.write(f"Min Score: {min_score}\n")
    file.write(f"Max Score: {max_score}\n")
    file.write(f"Mean Score: {mean_score}\n")
    file.write(f"Top Student: {top_student} with {top_score}\n")
    file.write(f"Lowest Student: {lowest_student} with {lowest_score}\n")
    
    print("File saved")
        

