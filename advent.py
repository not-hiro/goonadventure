health = 100
coins = 0

def check_health():

    if health <= 0:
        print("u died bruh!")
        print("GAME OVER")
    
def show_health():    
    print("---------Player stats--------")
    print("Name: ",name)
    print("Health: ",health)
    print("Coins ",coins)
    print("-----------------------------")
    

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
        coins = coins + 50
        print("u've found 50 coins")
        show_health()

    elif dec2 == "no":
        print("Avoiding the room")
        dec3 = input("You see a blue door, open it?\n").lower()
        if dec3 == "yes":
            health = health - 50
            check_health()
            print("u encounter bats, they bit u")
            show_health()

        elif dec3 == "no":
            print("u avoided the blue door")
            show_health()

        else: 
            print("say yes or no, player")

    else:
        print("say yes or no, player")

elif dec1 == "no":
    print("Okay Coward")
    show_health()

else :
    print("invalid choice")


