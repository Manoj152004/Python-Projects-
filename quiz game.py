# i have made a game using if else statment only and that is quiz game 
print("Welcome to the quiz game made by me")

try:
    add = 0
    game = input("Do you wanna play game 'Yes' , 'No' :")
 
    if (game.lower() != "yes" ):
        print('No worries try again and if you choose integer then choose right keyword')
    else:
        print("Okay let's play my lion can do this \n")
        answer = input("what is  4 + 4 :")
        if (answer == '8' ):
            print("Right!")
            add +=1
        else:
            print('wrong answer')
            
        answer = input("what is  2 + 4 :")
        if (answer == '6' ):
            print("Right!")
            add +=1
        else:
            print('wrong answer')
            
        answer = input("what is  4 + 44 :")
        if (answer == '48' ):
            print("Right!")
            add +=1
        else:
            print('wrong answer')
        
        answer = input("what is  122 + 44 :")
        if (answer == '166' ):
            print("Right!")
            add +=1
        else:
            print('wrong answer')
            
        if (add <=2):
            print(f"Try better you score {add} is low", end="")
            print(f" \tand the total percentage is {(add/4)*100}")
        elif(add >=3):
            print(f"you have given {add} correct answer good job ! you can clear upsc",end="")
            print(f"\tthe total percentage is {(add/4)*100}")
except ValueError as e:
    print("chosse the right keyword")
    
    
