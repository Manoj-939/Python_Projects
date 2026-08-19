class ATM:
    def __init__(self,balance):
        self.balance=balance
        self.show_mini_stmt=[] 
    def check_balance(self):
        print(f'the available balance in the account is {self.balance}')
    def show_mini_statement(self):
        if len(self.show_mini_stmt)==0:
                print("No Transaction found")
        else:
            for i in self.show_mini_stmt:
                print(i)
            print(f"Available Balance:${self.balance}")
class Transaction(ATM):
     def credit(self):
          amount=float(input("Enter the amount to credit: "))
          if amount<=0:
                  print("Please enter a positive amount.")
          else:
                  self.balance+=amount 
                  self.show_mini_stmt.append(f"Credited:${amount}")
                  print(f"${amount} credited to your account")
          
     def debit(self):
        amount=float(input("Enter amount to debit: "))
        if amount<=0:
            print("Please enter a positive amount.")
        elif amount>self.balance:
            print("Insufficient Balance")
        else:
            self.balance-=amount 
            self.show_mini_stmt.append(f"Debited:${amount}")
            print(f"${amount} debited from your account")
class user(Transaction):
     
     def menu(self):
          while True:
               print("\nATM menu:")
               print("1.Credit")
               print("2.Debit")
               print("3.Balance")        
               print("4.Mini Statement")
               print("5.Exit")
               
               choice=input("Enter your choice: ")
               if choice=="1":
                self.credit()
               elif choice=="2":
                self.debit()
               elif choice=="3":
                self.check_balance()

               elif choice=="4":
                self.show_mini_statement()
               elif choice=="5":
                print("Thank You for using ATM  Good Bye")
                break
               else:
                print("Invalid choice!")
obj=user(55000)
obj.menu()