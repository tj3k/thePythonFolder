#pyfunc

def theScarn():
    print("\nJump to the right, and shake a hand")
    print("Jump to the left, and shake that hand")
    print("Meet some friends and tie some yarn,\nand that's how you do the Scarn.")
    retry()

def retry():
    choice=input("\nWant to try again...? (y or n) :  ")
    if choice == "y":
        theScarn()
    elif choice == "n":
        print("\n\n...We will meet again...")
    else:
        print("\n\noh, a free thinker? enjoy that life whilst you can...")

def theScarn2():
        print("\nJump to the left, and shake them hand")
        print("Jump to the right, and shake this hand")
        print("Meet some friends and tie some scarn,\nand that's how you do the Yarn.")
        answer = input("\nWant to try again...? (y or n) :  ")
        # return answer
        retry2(answer)

def retry2(answer):
    if answer == "y":
        theScarn2()
    elif answer == "n":
        print("\n\n...We will meet again...")
    else:
        print("\n\noh, a three finker? enjoy that life whilst you can...")


# theScarn2()

print("~ ~ The Scarn ~ ~")
deci = input("\nNormal or Funky Mode ? (type 1 or 2): ")

if deci == "1":
    theScarn()
elif deci == "2":
    theScarn2()