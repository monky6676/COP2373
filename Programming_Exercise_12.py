#Imports both numpy and csv
import numpy as np
import csv

#Creates lists to store students info
First_Name = []
Last_Name = []
Exam_Grade_1 = []
Exam_Grade_2 = []
Exam_Grade_3 = []

#Opens the "grades.csv" file and reads it
with open("grades.csv", "r") as file:
    reader = csv.DictReader(file)

#Students exam information from the columns
    for row in reader:
        First_Name.append(row["First Name"])
        Last_Name.append(row["Last Name"])
        Exam_Grade_1.append(float(row["Exam Grade 1"]))
        Exam_Grade_2.append(float(row["Exam Grade 2"]))
        Exam_Grade_3.append(float(row["Exam Grade 3"]))

exams = {
    "Exam Grade 1": Exam_Grade_1,
    "Exam Grade 2": Exam_Grade_2,
    "Exam Grade 3": Exam_Grade_3,
}

#Sets the minium grade to pass
Passing_grades = 60

#Gives function to calculate the exams grades & statistics
def calculate_grades(scores,name):

#Converts into numPy array
    scores = np.array(scores)

#Gives exam name
    print("\n" + name + " grades")
    print("-" * 35)

#Gives all the statistics
    print("Mean:", np.mean(scores))
    print("Median:", np.median(scores))
    print("Standard Deviation:", np.std(scores))
    print("Min:", np.min(scores))
    print("Max:", np.max(scores))

#Gives stats for each exam
for exam_name, scores in exams.items():
    calculate_grades(scores,exam_name)

    print("\nStudents who passed")

    for i in range(len(First_Name)):
        if scores[i] >= Passing_grades:
            print(First_Name[i], Last_Name[i], "-", scores[i])

    print("\nStudents who failed")

    for i in range(len(First_Name)):
        if scores[i] < Passing_grades:
            print(First_Name[i], Last_Name[i], "-", scores[i])

#Gives all of the exam scores for all 3
all_scores = Exam_Grade_1 + Exam_Grade_2 + Exam_Grade_3

calculate_grades(all_scores, "Overall (All Three)")

print("\nAll grades & overall grades shown.")