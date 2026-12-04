import matplotlib.pyplot as plt

# Student Grade Calculator
print("===== Student Marks Calculator =====\n")

# Get number of subjects
subjects = int(input("Enter the number of subjects: "))

while subjects <= 0:
    print("Please enter at least one subject.")
    subjects = int(input("Enter the number of subjects: "))

# Initialize a list to store subject names
subject_names = []

# Get subject names
for i in range(subjects):
    name = input(f"Enter subject {i + 1} name: ")
    subject_names.append(name)

# Initialize a list to store marks
marks = []

# Get marks for each subject
for subject in subject_names:
    mark = int(input(f"Enter marks for {subject}: "))
    while mark < 0 or mark > 100:
        print("Marks should be between 0 and 100.")
        mark = int(input(f"Enter marks for {subject}: "))
    marks.append(mark)

# Calculate total marks
total = sum(marks)

# Calculate average
average = total / subjects

# Display results
print("\n===== Student Results =====")
print("Subjects:", subject_names)
print("Marks:", marks)
print("Total marks:", total)
print("Average marks:", average)

# Display Grades

if average >= 90:
    grade = "A+"

elif average >= 80:
    grade = "A"

elif average >= 70:
    grade = "B"

elif average >= 60:
    grade = "C"

else:
    grade = "D (Fail)"

print("Grade:", grade)

#Display marks graph
plt.bar(subject_names,marks)
plt.ylim(0,100)
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.title("Student Marks Graph")

plt.show()