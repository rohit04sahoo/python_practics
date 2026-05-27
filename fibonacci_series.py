# fiboacci Series is the sum of th previous two numbers in the series

def fibonacci(n):
    a= 0
    b= 1
    for i in range(n):
        print(a, end=" ")
        c= a+b
        a=b
        b=c

input_number= int(input('Enter number:'))
fibonacci(input_number) 

number= int(input('Enter number2:'))
a= 0
b= 1
for i in range(number):
    print(a, end=" ")
    c= a+b
    a=b
    b=c
