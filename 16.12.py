text = input("Введите текст: ")

count = 0

for char in text:
    if char == '(':
        count += 1
    elif char == ')':
        count -= 1
    if count < 0:
        break

if count == 0:
    print("Всё корректно")
else:
    print("Ошибка")