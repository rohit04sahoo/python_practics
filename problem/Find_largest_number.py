# Find the largest number.
number = [12, 45, 2, 89, 34]
print(max(number))

#Find the largest number without using (Max)?
largest = number[0] 
for i in number:
    if i> largest:
        largest = i
print (largest)
