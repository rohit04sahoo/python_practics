number = [12, 45, 2, 89, 34]
print(min(number))

#without using (min)
smallest= number[0]
for i in number:
    if i < smallest:
        smallest = i
print(smallest)


# def funtion use 
def smallest_number(list):
    smallest = list[0]
    for i in list:
        if i < smallest:
            smallest = i
    return smallest
number = [12, 45, 2, 89, 34]
print(smallest_number(number))
