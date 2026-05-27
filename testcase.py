#  IS A STRING A PALINDROME?
#  A palindrome is a string that reads the same backward as forward. For example, "madam" and "racecar" are palindromes, while "hello" is not.

s = input().strip()

if s == s[::-1]:
    print("YES")
else:
    print("NO")

s = input().strip()
print(s [::-1])
print(s)
# s=s[::-1]
if s == s[::-1]:
    print("yes")
else:
    print('no')