text = input()
words = text.split()
first_word = words[0]
result = []


for word in words[1:]:
    if word != first_word and len(word) == len(set(word)):
        result.append(word)


for word in result:
    print(word)
