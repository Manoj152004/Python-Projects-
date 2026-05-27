import random
answer = input("do you wanna play game : ")

if (answer.lower() != 'yes'):
    print("Okay no worry")
else:
    print("let's play then :")
    attempt = 0
    b = int(input("give us range how high :"))
    a = random.randint(1,b)
    while True:
        attempt +=1
        word = int(input("guess the  number : "))
        if (word == a):
            print("you got this")
            break
        elif (word < a):
            print("choose higher number")
        elif(word > a):
            print("Choose lower number ")
        else:
            print("Something went wrong")
      
if (attempt <=5):
    print(f"you guessed the number in {attempt} attempt you smarty cool person i love you smartness :) ")
else:
    print(f"looser with having bad luck you guessed the number in {attempt} shame on you go and watch filthy show")

 