#it's adventure game
name = input("Enter your name :")
print(f"Welcome {name} to this adventure ")

answer = input("You are on dirt road , it has come to an end you have to go left and right . which way would you like to go (left / right):").lower()
if (answer == "left"):
    answer = input("you come to river , you can walk around it or swim across ? type to walk to (walk) around and (swim )to swim across :").lower()
    
    if (answer == "swim"):
        print("You swam across and eaten by an aligator")
    elif(answer == "walk"):
        print("You walked for many miles. and run out of water and you lost the game.")
    else:
        print('Not a valid option .You lose')
elif(answer=='right'):
    answer = input("You come to bridge , it looks wobbly do you want to across it or head back (cross/back)? :").lower()
    
    if (answer=="back"):
        print("You go back and lose")
    elif (answer == "cross"):
        answer = input("you cross the bridge ,and met the stranger . Do you want to talk with stranger (Yes / No)").lower()
        
        if (answer == "yes"):
            print("You talk to stranger and they give you gold.You WIN !")
        elif(answer == "no"):
            print("You ignore the stranger and they are offened and .You lose")
        else:
            print("Not a valid option .You lose")