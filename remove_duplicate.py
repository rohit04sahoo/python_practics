# remove duplicates from a list
a =[1,2,2,3,4,4,5]
b= []
for i in a:
    if i not in b:
        b.append(i)
print(b)

arr = [1,2,2,3,4,4,5]
ar2 = []
print (list(set(arr)))

#what is list and set?
#list is a collection which is ordered and changeable. Allows duplicate members.
#set is a collection which is unordered and unindexed. No duplicate members.