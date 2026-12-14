# what is walrus operator in python
# The walrus operator, introduced in Python 3.8,
#  is a new assignment expression operator that allows you to assign values to variables as part of an expression. 
# It is represented by the symbol `:=`.
# The walrus operator can be used in situations where you want to assign a value to a variable and use that value in the same expression.
# Here is an example of how to use the walrus operator:
data =[10,20,30,40,50]
# n= len(data)
i=0
# while i < n:
#     print(data[i])
#     i += 1
while i< (n:=len(data)):
    print(data[i])
    i += 1