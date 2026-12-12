
print("===========SMART BANKING SYSTEM==========")

# account creation
customer_name = input("enter a holder's name:")
account_number = int(input("enter a account number:"))
account_type = input("enter a account type(Savings/Current):")
initial_balance = 0

#details
detail = {
    "customer name": customer_name,
    "account_number": account_number,
    "account_type": account_type,
    "initial_balance": 0
}    

# Deposit MOney

current_balance = 10000
deposite_amount = float(input("enter a deposite amount"))
new_balance = current_balance + deposite_amount


# Withdraw Money
withdraw_amount = float(input("enter withdraw amount:"))

if withdraw_amount <=0:
    print("Invalid amount")
elif withdraw_amount <= current_balance:
    current_balance = current_balance - withdraw_amount
    print("withdraw_successful")
else:
    print("Insufficient balance")

    
#Transection Categories
transaction_type = {"Deposit", "Withdrawal"}

#account Summary

print("========ACCOUNT SUMMARY=======")
print("customer_name", customer_name)
print("account_number", account_number)
print("account_type", account_type)
print("initial_balance", initial_balance)
print("Current_balance", current_balance)
print("Transaction categories", transaction_type)
