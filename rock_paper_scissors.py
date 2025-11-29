import random as rand

print("===================Rock Paper Scissors==================1) ✊2) ✋3) ✌️")
choice = int(input(("Player Choose a Number from 1-3")))

cpu = rand.randint(1,3)
print(cpu)
if choice == cpu:
    print("Tie")
elif choice == 1 and cpu == 2 :
    print("CPU wins")
elif(choice == 1 and cpu == 3):
    print('PLayer wins')
elif(choice == 2 and cpu == 1):
    print('PLayer wins')
elif(choice == 2 and cpu == 3):
    print('CPU wins')
elif(choice == 3 and cpu == 1):
    print('CPU wins')
elif(choice == 3 and cpu == 2):
    print('Player wins')
