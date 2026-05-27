s= "madam"
if s== s[ : :-1]:
    print("palindrome")
else :
    print("non-palindrome")

s = "jake"
print(s == s[::-1])

s ="madam"
rev =""

for i in s:
    rev= i + rev
if s==rev:
    print("is palindrome")
else:
    print("not palindrome")
