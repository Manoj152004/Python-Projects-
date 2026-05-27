import random 

computer_wins = 0
you_wins = 0
game = input('Do you wanna play game yes or no :')
if (game != 'yes'):
    print("Okay  dear")
else:
        options = ["rock","paper","scissors"]
        while True:
            user_input = input("Type rock . paper . scissors . or q for quit : ").lower()
            if (user_input =='q'):
                print("Game end")
                break
            if user_input not in options:
                continue
            random_number = random.randint(0,2)
            # rock:0, paper:1, scissors:2
            computer_pick = options[random_number]
            print(f"computer picked {computer_pick} and you pick {user_input}")
            
            if(user_input==computer_pick):
                print("Draw!")
            elif (user_input =='rock' and computer_pick=='scissors'):
                print("You win")
                you_wins +=1
            elif(user_input == 'paper' and computer_pick =='rock'):
                print("You win!")
                you_wins +=1
            elif(user_input =='scissors' and computer_pick =='paper'):
                print("You win!")
                you_wins +=1
                
            else:
                print("You lost !")
                computer_wins +=1
        print(f"You won {you_wins} \tAnd computer win {computer_wins} ")
        print("Goodbye")