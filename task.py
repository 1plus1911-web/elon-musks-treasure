print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('You are at a crossroad, where do you want to go?'
                ' type "left" or "right".\n').lower()
if choice1 == "left":
    question1 = input('You\'ve come to a lake. '
                      'There is an island in the middle of lake.'
                      'Type "wait" to wait for a boat.Type"swim" '
                      'to swim across.\n')
    if question1 == "wait":
        door1 = input('You come to land and there is a home with '
                      'different doors '
                      'Which door you open? "Red" Red door.'
                      '"Blue" Blue door."Yellow" Yellow door.\n').lower()
        if door1 == "Yellow":
            print("You just find Elon musk\'s all money.You Win The game")
        elif door1 == "Blue":
            print("In this room lots of Alien and they will eat you.Game over")
        elif door1 == "Red":
            print("You burned by Elon musk\'s security.Game over")
        else:
            print("This door does not exists.Game over")
    else:
        print("You fell in lake.Game over")
else:
    print("You fell in hole.Game over.")
