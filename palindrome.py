import sys

if len(sys.argv) == 2:
    s = sys.argv[1]
else:
    s = "madam"    

if s == s[::-1]:
    print(s, "is a Palindrome")
else:
    print(s, "is Not a Palindrome")
