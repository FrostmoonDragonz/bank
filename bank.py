import random 
balance = random.randint(1, 500)

def amount(balance):
    print(balance)
    

def withdraw(balance):
    withdrawing = int(input("How much are you taking out?:"))

    if balance < withdrawing:
        print("Sorry, this transaction is not possible.")
    if balance > withdrawing:
        outcome =  balance - withdrawing
        print(outcome)
def deposit(balance):
    depositing = int(input("How much to you want to deposit?"))
    outcome = balance + depositing
    print(outcome)
    



done = False
while not done:
    option = int(input("What would you like to do today? \n(1)See your balance??\n(2)Withdraw cash?\n(3)Make a deposit?\n(4)Done?"))
    if option == 1:
        amount(balance)
    if option == 2:
        withdraw(balance)
    if option == 3:
        deposit(balance)
    if option == 4:
        done = True  
        break
     
print("Done")