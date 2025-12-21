# count how many times a character appears in string
s = input("Enter string: ")
ch = input("Enter character: ")

count = 0
for c in s:
    if c == ch:
        count += 1

print("Count =", count)
