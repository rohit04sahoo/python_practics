#Find the largest 

data =(10,20,0,30,49,39,50,49,40)
print(data.index(50,4,-2))

# find the maximum value in the tuple
print(max(data))

#find the minimum and maximum value in the list without using max and min funtion
max1=data[0]
min1= data[0]
for i in data:
    if i > max1:
        max1= i
    elif i < min1:
        min1=i
print ("Maximum value in the tuple is:",max1)
print ("Minimum value in the tuple is:",min1)

print("all() function:", all(data))
#if inside of the tuple is any zero then it will return false otherwise true

print("any() function:", any(data))

print("soted() function:", sorted(data))