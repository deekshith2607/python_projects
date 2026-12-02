#bank simulation
import uuid

class bank:
    def __init__(self,brach_name ,place):
        self.brach_name = brach_name
        self.address = place
        self.__accounts = {}

        #methonds

    def createAccount(self, type):
            acno =  int(uuid.uuid4().int % 9000000) + 1000000
            name = input("Enter holder's name : ")
            pin = int(input("cretae a new 4 degit pin : "))
            if type == "saving":
                new_ac = savingsAccount(name,acno,pin)
                self.__accounts[acno] = new_ac
                print(f"Account created successfully ..\n Your Account number is = {acno}")
            elif type == "current":
                new_ac = current_account(name,acno,pin)
                self.__accounts[acno] = new_ac
                print(f"Account created successfully ..\n Your Account number is = {acno}")
            else:
                 print("Invalid account type !!")

            


    def get_account(self,acno):
            if acno in self.__accounts :
                return self.__accounts[acno]
            else:
                 print("Account not found !")
                  

class account(bank):
    def __init__(self,name,acno,pin):
         self.brach_name= name
         self._acno = acno
         self._balence =0
         self.intrest =0
         self.__pin = pin

    def deposite(self):
         amount = int(input("Enter amount to deposit : "))
         if amount >=0:
              self._balence += amount
              print(f"Deposite succesful . Total balence = {self._balence}")
         else:
              print("Invalid amount .")


    def withdraw(self):
        amount = int(input("Enter amount to withdraw : "))
        if self._balence >= amount:
            self._balence -= amount
            print(f"Withdrw succesful . balence = {self._balence}")
        else:
             print("Insufficient balence .")

              
    def check_balence(self):
         print(f"Your current balence = {self._balence}")

    def check_pin(self,pin):
         if self.__pin == pin :
              return True
         else:
              return False

class savingsAccount(account):
    def calc_interest(self,rate,time):
         intrest = (self._balence *rate*time )
         self._balence+= intrest
         

class current_account(account):
     def withdraw(self):
            overdraft = 1000
            amount = int(input("Enter amount to withdraw : "))
            if self._balence + overdraft  >= amount:
                self._balence -= amount
                print(f"Withdrw succesful . balence = {self._balence}")
            else:
                 print("Insufficient balence .")

     def calc_interest(self,rate,time):
             intrest = (self._balence *rate*time )
             self._balence+= intrest
    
#bank created
dbk = bank("deekshith bank karnataka","kadeshivalaya")

#bank menu 
def bankMenu():
     print("-------Deekshith bank------- ")
     print("1.Create Account \n2.My Account \n3.Exit")
#accout menu

def acmenue():
     print("----Welcom----")
     print("1. Check balence \n2. Withdraw \n3.deposite \n4. Exit ")

# account operation functionallity

def account_op():
     acno = int(input("Enter your account number : "))
     myac = dbk.get_account(acno)
  
     if myac :
        pin = int(input("enter your pin : "))
        if myac.check_pin(pin):
              while(True):
                   acmenue()
                   ch = int(input("Enter your choice (1,2,3,4) : "))
                   if ch == 1:
                          myac.check_balence()
                   elif ch== 2:
                     myac.withdraw()
                   elif ch == 3:
                    myac.deposite()
                   elif ch ==4:
                     print("Exiting..")
                     break
                   else:
                       print("invaild choice")
        else:
            print("pin is no correct .try again..")
                




while True:
    bankMenu()
    ch = int(input("Enter your choice (1,2,3) : "))

    if ch ==1:
         type = input("What kind Account would you like to create (saving or current) :")
         dbk.createAccount(type)
    elif ch ==2 :
        account_op()

    elif ch == 3: 
         print("Exiting . Visit again..")
         break
    else:
         print("Invaild choice . try again")
