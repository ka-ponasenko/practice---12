def winner():
    text = input()
    towns = text.split()
    
    for i in range(len(towns)):
        if towns[i][-1].lower() != towns[i+1][0].lower():
            violator_index = i + 1            
            
            if violator_index % 2 == 0: 
                return "Выиграл Петя"   
            else:                        
                return "Выиграл Вася"   
    
    return "Выиграл Петя" if len(towns) % 2 != 0 else "Выиграл Вася"

print(winner())
