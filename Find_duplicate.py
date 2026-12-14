#find the duplicate elements in the list
arr = [1, 2, 3, 2, 4, 1]
duplicate =[]

for i in arr:
    if arr.count(i)>1 and i not in duplicate :
        duplicate.append(i)
print(duplicate)

#remove duplicate of the list
arr = [1, 2, 3, 2, 4, 1,5,5]
duplicate=[]

for i in arr:
    if i not in duplicate:
        duplicate.append(i)
print(duplicate)

