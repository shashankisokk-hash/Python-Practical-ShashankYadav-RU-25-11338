# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts=0
    interest_rate=4
    def __init__(self,number):
        self._number=number
        self.__balance=0
        self.history=[]
        BankAccount.total_accounts+=1
    @staticmethod
    def validate(number): return number.isdigit() and len(number)==6
    @classmethod
    def update_rate(cls,rate): cls.interest_rate=rate
    def deposit(self,amount):
        if amount<=0: raise ValueError('Invalid amount')
        self.__balance+=amount; self.history.append(('Deposit',amount))
    def withdraw(self,amount):
        if not 0<amount<=self.__balance: raise ValueError('Invalid amount or insufficient balance')
        self.__balance-=amount; self.history.append(('Withdrawal',amount))
    def transfer(self,other,amount):
        self.withdraw(amount); other.deposit(amount)
    def show(self): print(self._number,self.__balance,self.history)
accounts={}
while True:
    c=input('1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Show 6 Rate 0 Exit: ')
    if c=='0': break
    try:
        if c=='6': BankAccount.update_rate(float(input('Rate: '))); continue
        n=input('Account number: ')
        if c=='1':
            if not BankAccount.validate(n) or n in accounts: raise ValueError('Invalid or duplicate account')
            accounts[n]=BankAccount(n)
        elif c=='2': accounts[n].deposit(float(input('Amount: ')))
        elif c=='3': accounts[n].withdraw(float(input('Amount: ')))
        elif c=='4': accounts[n].transfer(accounts[input('Destination: ')],float(input('Amount: ')))
        elif c=='5': accounts[n].show()
    except (ValueError,KeyError) as e: print(e)
