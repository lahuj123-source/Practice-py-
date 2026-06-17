print("=== Student Result System ===")

name = input("Enter Student Name: ")

m1 = int(input("Enter Marathi Marks: "))
m2 = int(input("Enter English Marks: "))
m3 = int(input("Enter Maths Marks: "))

total = m1 + m2 + m3
percentage = total / 3

print("\n----- Result -----")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")