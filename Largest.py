c= [1,3453,23,45,67,89,90]
largest= c[0]
for i in c:
    if i> largest:
        largest = i
print("largest number is:", largest)

# --- IGNORE ---
c= [1,23,45,67,89,90]
print(max(c))