# group words containing same letters together.
# ->input an array/list of words
# ->output=list of groups,where each group contains words with the same letter
# e.g {tea,eat.....},{tan,nat....}

words = input("Enter words separated by space: ").split()
groups = {}   #dictionary

for word in words:
    key = "".join(sorted(word))
    if key in groups:
        groups[key].append(word)
    else:
        groups[key] = [word]

result = list(groups.values())
print(result)
