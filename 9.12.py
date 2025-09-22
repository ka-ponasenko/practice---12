text = input()
words = text.split()

for i in range(len(words)):
    if words.count(words[i]) == 2:
        print(words[i])
        break