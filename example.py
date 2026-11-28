grade1 = float(input("1.grade"))
grade2 = float(input("2.grade"))
grade3 = float(input("3.grade"))

average = (grade1 + grade2 + grade3) / 3

print(f"Your grade: {average:.2f}")

if average >= 85:
    print("A+")
elif average >= 70:
    print("A")
elif average >= 60:
    print("B+")
else: 
    print("fail")
    
