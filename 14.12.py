hint = input("Введите подсказку: ")
word = input("Введите загаданное слово: ").lower()


print("\n" * 25)


attempts = 10
guessed_letters = set()
hidden_word = "*" * len(word)


while attempts > 0:
    print(hint)
    print(hidden_word)
    
    choice = input("Буква или слово (0 - буква, 1 - слово)? ")
    
    if choice == "0":
        letter = input("Буква: ")
        if letter in word:
            guessed_letters.add(letter)
            hidden_word = "".join([char if char in guessed_letters else "*" for char in word])
        else:
            attempts -= 1
            print(f"Осталось попыток: {attempts}")
    
    elif choice == "1":
        guess = input("Слово: ")
        if guess == word:
            print("Победа!")
            break
        else:
            print("Неверное слово!")
            attempts -= 1

if attempts == 0:
    print("Проигрыш!")