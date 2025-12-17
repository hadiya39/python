# program to check if a string containing paranthesis/brackets/braces is valid

s = input("Enter string: ")
stack = []
valid = True

for ch in s:
    if ch == "(" or ch == "[" or ch == "{":
        stack.append(ch)

    elif ch == ")" or ch == "]" or ch == "}":
        if stack == []:
            valid = False
            break

        top = stack.pop()

        if (ch == ")" and top != "(") or \
           (ch == "]" and top != "[") or \
           (ch == "}" and top != "{"):
            valid = False
            break

if stack != []:
    valid = False

if valid:
    print("Valid string")
else:
    print("Invalid string")
