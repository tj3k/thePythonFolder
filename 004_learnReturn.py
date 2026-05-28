#004_learnReturn

def withdraw_number(balanceCurrent, amount):
    if (balanceCurrent >= amount):
        balanceCurrent = balanceCurrent - amount
        return balanceCurrent   #return take out value from local func, which would then be used on outer things. DUH!
    

balance = withdraw_number(200,160) #value would be what was calculated inside local func. DOI!

print("The Current Number is " + balance)

if (balance <= 100):
    print("\nLet's add numbers")
else:
    print("\nYou're all good")

def isOdd(num):
    return num % 2 == 0

if isOdd(6):
    print("6 is even")
else:
    print("6 is not even")