class InsufficientFundsError(Exception):
    pass
class BankAccount:
        def __init__(self,balance):
            self.balance=balance
    
    
        def deposit(self,amount):
            self.balance+=amount
            return self.balance
        
        def withdraw(self,amount):
            if amount>self.balance:
                raise InsufficientFundsError(f"cannot withdraw{amount}.Insufficient funds")
            else:
                return f"Amount:{amount},Your balance is{self.balance}"
        def get_balance(self):
            return self.balance
account1=BankAccount(1000)        
account1.deposit(13672892)   
result=account1.get_balance() 
print(result)             
try:
    account1.withdraw(500)    # This should raise InsufficientFundsError
except InsufficientFundsError as e:
    print(e)                    # Print the error message
