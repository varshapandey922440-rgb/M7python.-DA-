string = "w3resource"
char_count = {}

for ch in string:
    char_count[ch] = char_count.get(ch, 0) + 1

print(char_count)