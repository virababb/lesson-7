print("Please enter the marks obtained in 5 subjects: ")

mark1 = int(input())
mark2 = int(input())
mark3 = int(input())
mark4 = int(input())
mark5 = int(input())

tot = mark1 + mark2 + mark3 + mark4 + mark5

average = tot/5

if average >= 91 and average <= 100:
    print("Your grade is A+")
elif average >= 81 and average <= 91:
    print("Your grade is A")
elif average >= 71 and average <= 81:
    print("Your grade is B+")
elif average >= 61 and average <= 71:
    print("Your grade is B")
else:
    print("passed")