text = input()
max = 1
count = 1

for i in range(1, len(text)):
    if text[i] == text[i-1] == " ":
        count += 1
        if count > max:
            max = count
    else:
        count = 1

print(max)
