#who to adding multiplw items using manual programming
studets = {}
n= int(input("Enter number of students: "))
for i in range(n):
    roll= int(input('Enter roll number: '))
    name= input(f'Enter name of student{roll}: ')
    marks= float(input(f'Enter marks{roll}-{name}: '))
    if roll not in studets:
        studets[roll]=  name,marks
    else:
        print(f'Roll number {roll} already exists. Please enter a unique roll number.')
print(studets)