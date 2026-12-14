
# STUDENT GRADE CALCULATOR
# Created by Sara

name = "Abel"

math = 85
english = 90
biology = 78
physics = 87

total = math + english + biology + physics
average = total / 4

print("===== STUDENT REPORT =====")
print(name)
print(math)
print(english)
print(biology)
print(physics)
print(total)
print(average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 70:
    print("Grade: C")
elif average >= 60:
    print("Grade: D")
else:
    print("Grade: F")

print("==========================")
