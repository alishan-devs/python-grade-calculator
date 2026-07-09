# for get input from the user.
marks = int(input("Please, Enter Your Marks (out of 100):"))

# grade calculationn using conditional statements(if,elif,else).
if (marks >= 90):
    grade = "A+"
elif (marks >= 80):
    grade = "A"
elif (marks >= 70):
    grade = "B"
elif (marks >= 60):
    grade = "C"
elif (marks >= 50):
    grade = "D"
else:
    grade = "Fail"
print(grade)