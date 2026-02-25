produkt  = []

while True:
    action = input("1-dobavit, 2-pokazat, 3-vivod: ")
    
    if action == "1":
        item = input("Tovar: ")
        produkt.append(item)
        
    elif action == "2":
        print(produkt)
        
    elif action == "3":
        break