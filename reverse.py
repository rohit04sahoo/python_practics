# in built funtion to reverse a string

n= "hello"
print (n[ : :-1])

s ="12345"
print (s[ : :-1]) 

# whitout using in bulin funtion to reverse a sting

n="hello"
rev = ""

for i in n:         #h + ""
    rev = i + rev   #e + h
print (rev)         #l + eh
                    #l + eh
                    #o + lleh
                   #olleh


#in while loop
name = "rohit"
r_name= ""
count= len(name)

while count>0:
    r_name= r_name+name[count-1]
    count= count-1
print('rev:', r_name)

class Reverse:
    def reverse(string):
        return string[::-1]
    print(reverse("hello"))

print ("2nd",Reverse.reverse("hello"))