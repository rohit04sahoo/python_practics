#using the set funtion?

data =[5,5,10,10,4,3,5,5,3,6]

# print(list(set(data)))

# #order is not preserved
# visited_element= []
# for i in data:
#     if i not in visited_element:
#         visited_element.append(i)
# print(visited_element)


#using enumerate
visited_element= []
print(enumerate(data))

for inx,element in enumerate(data):
    if element not in data[:inx]:
        visited_element.append(element)
print(visited_element)

print("using key: ", list(dict.fromkeys(data)))