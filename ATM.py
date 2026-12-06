class Atm:
    def __init__(self):
        self.pin=" "
        self.balance=0
        self.menu()
    def menu(self):
        user_input=input('''
                  Heello, how would you like to process
                  1.Enter 1 to  create pin
                  2.Enter 2 to deposit
                  3.Enter 3 to withdraw
                  4.Enter 4 to check balance
                  5.Enter 5 to exit
        ''')
        if user_input == "1":
            self.create_pin()
        elif user_input == "2":
            self.deposit()
        elif user_input == "3":
            self.withdraw()
        elif user_input == "4":
            self.check_balance()
        else:
            print("Bye")
    def create_pin(self):
        self.pin = input("Enter your pin:")
        print("Pin succefully")
        self.menu()
    def deposit(self):
        temp = input("Enter your pin :")
        if temp == self.pin:
            amount = int(input("Enter the amount "))
            self.balance = self.balance + amount
            print("Deposit succefully")
        else:
            print('Invalid pin')
        self.menu()
    def withdraw(self):
        temp = input("enter your pin")
        if temp == self.pin:
            amount = int(input("Enter your amount"))
            if amount < self.balance:
                self.balance -= amount
                print("operation succefully")
            else:
                print("Ivalid pin")
            self.menu()
    def check_balance(self):
        temp = input("Enter you pin")
        if temp == self.pin:
            print(self.balance)
        else:
            print("Invalid pin")
        self.menu()
obj = Atm()