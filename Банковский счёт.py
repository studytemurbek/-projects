class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print("Пополнение: ", amount)
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Снятие: ", amount)
        else:
            print("Недостатоно средств")
            
    def show_balance(self):
        print("Баланс: ", self.balance)
        
account = BankAccount("Ali", 1000)

account.deposit(500)
account.withdraw(200)
account.show_balance()