word_count = {}

with open("sample.txt", "r") as file:
    for word in file.read().split():
        word_count[word] = word_count.get(word, 0) + 1

print(word_count)