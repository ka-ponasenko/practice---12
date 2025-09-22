text = input()
words = text.split(" ")
sorted_words = sorted(words, key=len)

for word in sorted_words:
    print(word)