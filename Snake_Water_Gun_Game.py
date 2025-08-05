import random # that is use to chose random no ya options*

'''
1 for snake 
-1 for water
0 for gun

'''
computer = random.choice([-1,0,1])
youstr = input("Emter your choice: ")
youDict= {"s":1,"w":-1,"g":0}
reverseDict= {1:"snake",-1:"water",0:"Gun"}
you = youDict[youstr]
print(f"You chose {reverseDict[you]} \nComputer chose {reverseDict[computer]}")
if(computer == you):
    print("It's a Draw")
else:
 
 if(computer == -1 and you == 1):
    print("You Win!")
 elif(computer ==-1 and you == 0):
    print("You Lose!")

 elif(computer == 1 and you == -1):
    print("You lose!")

 elif(computer == 1 and you == 0):
    print("You Win!")

 elif(computer == 0 and you == -1):
    print("You win!")
 elif(computer == 0 and you == 1):
    print("You lose!")

 else:
    print("Something Went Wrong....")
