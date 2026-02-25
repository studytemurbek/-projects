expenses = []

while True:
    action = input("1-добавить, 2-показател, 3-выход: ")
    
    if action =="1":
        money = input("сколкаь расход: ")
        expenses.append(money)
        
    elif action =="2":
        print(expenses)
        
    elif action =="3":
        break