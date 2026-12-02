#BANKING APP
print("---- ACCOUNT NAME---")
account_name=input("ENTER YOUR ACCOUNT NAME:")
if account_name.isalpha():
    print("proceed")
else:
    print("check name again")
print("---- ACCOUNT ID----")
account_id=int(input("ENTER YOUR ID NUMBER:"))
if 10000000 <= account_id <= 99999999:
    print("procced")
else:
    print("check id again")
balance=int(input("enter the balance:"))
user=input("do you wanted to  login or register (login/register)")
if user=="register":
         print(f"Account registered successfully.\nName: {account_name}\nID: {account_id}")
elif user=="login":
         print( f"Account registered successfully.\nName: {account_name}\nID: {account_id}")
if user=="register"  :
     print("now continue the login process") 
if user=="login":
     check_balance=input("do you what to check balance(yes/no):")
     if check_balance=='yes':
          print(f"account_name:{account_name} \n account id:{account_id} \n balance:{balance}")

deposit_withdraw=input("do you wanted to (deposite/withdraw):")
deposit=int(input(" enter the deposite amount:"))
if deposit_withdraw=="deposite":
     print(f"deposited the ammount in to account:{deposit+balance}:")
if deposit_withdraw=="withdraw":
     withdraw=int(input("enter the withdraw amount:"))
     print(f"deposited the ammount in to account:{balance-withdraw}:")
transaction=input("do you want to check transaction (yes/No):")
from datetime import date

today = date.today()

if transaction == "yes":
    print(f"Date: {today}")
    if deposit_withdraw=="deposit":
         print(f" deposit: {deposit}")
         print(f"withdraw:not done")
elif deposit_withdraw=="withdraw":
          print(f" withdraw: {withdraw}")
          print(f"deposit:not done")
else:
    print("Exit")


  
