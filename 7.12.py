text = input()
words = text.split(" ")
len_words = []

for word in words:
    len_words.append(len(word))

print(min(len_words))

