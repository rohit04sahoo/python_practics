#1 find the largest number 
number = [12, 45, 2, 89, 34]

print (max(number))

num= number[0]
for i in number:
    if i> num:
        num=i
print (num)

#2 smallest number
number = [12, 45, 2, 89, 34]
num= number[0]
for i in number:
    if  i < num:
        num=i
print (num)
print (min(number))

#3 dictionary in update method
student = {'rohit': 1000, 'rahul': 2000, 'ramesh': 3000}

student. update ({'rohit': 5000})
print (student)
student .update({'ram':2000, 'lakhan':10000})
print (student)