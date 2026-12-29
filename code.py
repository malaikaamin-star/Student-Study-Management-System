name = input("Enter student name: ")

math = int(input("Enter Math marks: "))
computer = int(input("Enter Computer marks: "))
physics = int(input("Enter Physics marks: "))

total = math + computer + physics

percentage = (total / 300) * 100

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")