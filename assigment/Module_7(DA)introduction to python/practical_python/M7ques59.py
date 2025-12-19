string = "python"
result = {}

for ch in string:
    result[ch] = result.get(ch, 0) + 1

print(result)