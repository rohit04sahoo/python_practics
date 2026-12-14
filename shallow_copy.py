# shallow copy is a copy of an object where the contents are not copied recursively. Instead, it creates a new object and inserts references to the original objects found in the original. This means that if the original object contains other objects (like lists or dictionaries), the shallow copy will reference those same objects rather than creating new copies of them.
import copy
original_list = [[10,20], [3, 4]]
shallow= copy.copy(original_list)

print("original_list:", id(original_list), original_list)
print (id(original_list[0]), original_list[0])
print("shallow:", id(shallow),shallow)
print (id(shallow[0]), shallow[0])


# deep copy 
# deep copy creates a new outer object as well as independent copies of nested objects. So, changes in the copied object do not affect the original object.

deep = copy.deepcopy(original_list)

print("original_list:", id(original_list), original_list)
print (id(original_list[0]), original_list[0])
print("deep:", id(deep), deep)
print(id(deep[0]), deep[0])

