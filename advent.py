health = 100
coins = 0

print("-------------------------------------")
print("----------Welcome Player-------------")
print("-------------------------------------")

name = input("Enter ur adventurer name!\n")

print("Welcome", name)

print("Want to enter the dungeon?")

dec1 = input("will it be a yes or a no?\n").lower()

if dec1 == "yes":
    print("Entering the dungeon!")
    dec2 = input("You see a red door, open it?\n").lower()
    if dec2 == "yes":
        print("Entering mysterious room")
        print("A chest!")
        coins + 50
        print("u've found 50 coins, coin total:",coins)
    elif dec2 == "no":
        print("Avoiding the room")
    else :
        print("say yes or no, player")

elif dec1 == "no":
    print("Okay Coward")

else :
    print("invalid choice")


