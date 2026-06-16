balance = 3000

amount = int(input("Enter withdrawal amount: "))

if amount <= balance:
    if amount > 0:
        print("Withdrawal Successful")
    else:
        print("Invalid Amount")
else:
    print("Insufficient Balance")