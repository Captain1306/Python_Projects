marks = []
subjects = int(input("Enter number of subjects: "))
for i in range(subjects):
    mark = int(input(f"Enter marks for subject {i+1}: "))
    while mark < 0 or mark > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        mark = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)
total = sum(marks)
avg = total / len(marks)
print("------Result------")
print("Total Marks:", total)
print("Average:", avg)
if avg >= 90:
    print("Grade: A")
elif avg >= 80:
    print("Grade: B")
elif avg >= 70:
    print("Grade: C")
elif avg >= 60:
    print("Grade: D")
else:
    print("Grade: F")