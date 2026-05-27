# number of factorial of number 
input_number= int(input('Enter number:'))

ch=1
for i in range(1, input_number+1):
    ch= ch*i
print(ch)