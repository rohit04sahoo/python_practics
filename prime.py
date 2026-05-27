#prime number number which is only divisible by 1 and itself
n= int(input('Enter number: '))
r=0
for i in range(1, n+1):
    
    if n%i==0:
        r=r+1
if r==2:
    print('prime number')
else:
    print('not prime number')