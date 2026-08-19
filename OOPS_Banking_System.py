class Account:
    def __init__(self,username,password,balance=0):
        self.username=username
        self.password=password
        self.balance=balance
        self.ministatement=[]
    def deposit(self,amount):
        self.balance+=amount
        print(f"\n Amount deposited :{amount} \n Total Balance:{self.balance}") 
        self.ministatement.append(f"Credited:${amount}")
        print(f"${amount} credited to your account") 
    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
            print(f"\nAmount Withdrawn:{amount}\n Remaining Balance:{self.balance}")
            self.ministatement.append(f"Debited:${amount}")
            print(f"${amount} debited from your account")
        else:
            print("Insufficient Balance")
    def get_balance(self):
        return self.balance
    def get_mini_statement(self):
        if len(self.ministatement)==0:
                print("No Transaction found")
        else:
            print("Mini statement:")
            print(f"Username:{self.username}")
            for i in self.ministatement:
                    
                    
                    print(i)
            # print(f"Available Balance:${self.balance}")
          
            print(f"Current balance:{self.balance}")



class BankingSystem():
    def __init__(self):
        self.accounts={}

    def create_account(self,username,password):
        if username in self.accounts:
            print("Username already exists")
        else:
            self.accounts[username]=Account(username,password)
            print("\nAccount created Successfully")
            print("----------Welcome to Bank----------")
    def login(self,username,password):
        if username in self.accounts:
            account=self.accounts[username]
            if account.password==password:
                print("Login Success")
                return account
            else:
                print("Invalid password")
        else:
            print("Invalid Username")
        return None
bank=BankingSystem()
while True:
    print("\n")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")
    choice=input("Enter your choice(1-3): ")
    if choice=="1":
        username=input("Enter username: ")
        password=input("Enter password: ")
        bank.create_account(username,password)
    elif choice=="2":
            username=input("Enter username: ")
            password=input("Enter password: ")
            account=bank.login(username,password)
            if account is not None:
                
                print("\n")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Balance")
                print("4. Ministatement")
                print("5. Exit")
                choice=input("Enter your choice(1-5): ")

                if choice=="1":
                    amount=int(input("Enter amount to deposit: "))
                    account.deposit(amount)
                elif choice=="2":
                    amount=int(input("Enter amount to withdraw: "))
                    account.withdraw(amount)
                elif choice=="3":
                    print(f"Current balance:{account.get_balance()}")
                elif choice=="4":
                   account.get_mini_statement()
                elif choice=="5":
                    print("\n--------------Thank You Visit Again--------------")
                    break
                else:
                    print("Invalid Choice")
    elif choice=="3":
            print("\n--------------Thank You--------------")
            break
    else:
            print("Invalid choice")
            
        
        


