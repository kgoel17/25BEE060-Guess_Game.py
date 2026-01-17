import random
print("Guess a number between 1 to 10")
print("You have 3 attempts!!")
x=random.randint(1,10)
for i in range(3,0,-1):
    n=int(input("Guess the no.:"))
    if n==x:
        print("YOU WON!!")
        break
    else:
        print("TRY AGAIN , ATTEMPTS LEFT:",i-1)
print("The number  was:",x)