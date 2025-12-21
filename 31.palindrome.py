# check if a string is palindrome
s = input("Enter string: ")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")
