number = input("Введите четырехзначное число: ")


while len(number) != 4 or not number.isdigit() or len(set(number)) != 4:
    print("Ошибка!")
    number = input("Введите четырехзначное число: ")

print("\n" * 25)

for attempt in range(1, 11):
    answer = input("Введите число: ")
    

    while len(answer) != 4 or not answer.isdigit() or len(set(answer)) != 4:
        print("Ошибка!")
        answer = input("Введите число")
    
    bulls = 0
    cows = 0
    
    for i in range(4):
        if answer[i] == number[i]:
            bulls += 1
        elif answer[i] in number:
            cows += 1
    
    print(f"Быков: {bulls} Коров: {cows}")
    
    if bulls == 4:
        print("Победа!")
        break
else:
    print("Проигрыш!")