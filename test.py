#Find the largest number in list 
data = [5,10,24,28,87,101]

largest_number= data[0]
for i in data:
    if i > largest_number:
        largest_number= i
print(largest_number)

#find the smallest number in list
smallest_number= data[0]
for i in data:
    if i < smallest_number:
        smallest_number = i
print(smallest_number)

#find the 2nd largest number 
first_largest,second_largest= data[0], data [0]
for i in data:
    if i> first_largest:
        second_largest= first_largest
        first_largest=i
    elif i> second_largest:
        second_largest=i
print (second_largest)

#find the 2nd smallest 
first_smallest, second_smallest = float('inf'), float('inf')
for i in data:
    if i < first_smallest:
        second_smallest= first_smallest
        first_smallest= i
    elif i< second_smallest and i != first_smallest:
        second_smallest=i
print(second_smallest)
# print(first_smallest)
