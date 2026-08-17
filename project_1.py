# Snake , Water,gun

import random
computer =random.choice([-1,0,1])
youstr=input("Enter your choice:-")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"Snake",-1:"water",0:"Gun "}

you = youDict[youstr]

print(f"you chose{reverseDict[you]}\n computer chose:-{reverseDict[computer]}")
if(computer==you):
    print("Draw")

else:
    if(computer==-1 and you==1):
        print("You win")

    elif(computer==-1 and you==0):

      print("You lose")

    elif(computer==1 and you==0):
      print("You win")

    elif(computer==1 and you==-1):
      print("You lose")

    elif(computer==0 and you==1):
        print("You lose")
    elif(computer==0 and you==-1):
        print("You win")

    else:
      print("something went wrong")


