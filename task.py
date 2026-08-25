#Introduction to OOP CLASSES AND OBJECTS
#Create a class called BankAccount with the following attributes: -account number -balance -owner name -date opened 3.Create two BankAccount objects that can deposit, withdraw and display_info
class BankAccount:
    def __init__(self, account_number,balance,owner_name,date_opened):
        self.account_number = account_number
        self.balance = balance
        self.owner_name = owner_name
        self.date_opened=date_opened
#2.Give the above BankAccount class the following behaviour or methods: -deposit() -withdraw() -display_info() 

     
    def deposit(self,amount):
      self.balance += amount
      print(f"{self.owner_name} deposited KSHS: {amount}")
      
    def withdraw(self,amount):
      self.balance -= amount
      print(f"{self.owner_name} Withdrew KSHS: {amount}")
       
    def display_info(self):
          print(f'Account Number: {self.account_number}')
          print(f'Balance : {self.balance}')
          print(f'Owner : {self.owner_name}')
          print(f'Date Opened : {self.date_opened}')
    
#Creating the first object
Account1 = BankAccount(25483658, 209563, "Linda Tallam","2026-8-25")
print("-------Transactions-------")
Account1.deposit (68000)
Account1.withdraw (23000)
    
print("-------Account info-------")
Account1.display_info()

#Creating the second object
Account2 = BankAccount(19852304,54896, "Ben Maina","2026-8-25")
print("-------Transactions-------")
Account2.deposit (14000)
Account2.withdraw (2000)
    
print("-------Account info-------")
Account2.display_info()
