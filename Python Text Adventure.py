print ("Hello!")

#Ask the user for their name for this game

name = input("What is your name? ")

#System will repeat username
print ("Welcome, %s!" % name)



#Make a loop that has 1 - 3 quests
while True:
#Validating user imput between 1 - 2
    while True:
        userChoice = (input ("Type which number for a quest to take\n" "Quest 1\n" "Quest 2\n"))
        if userChoice == '1' or userChoice == '2':
            break
        else:
                print("Enter a valid quest inside the range (1-2)")


#System will display what quest was chosen for today's game
    print ("You chose, Quest %s.\n" % userChoice)

    #Quest 1 introduction
    if userChoice == '1':
        print("You are sleeping in bed.\n")

    
    #Quest 1 Introduction
      
        while True:
            playerInput = input("Do you wake up? (Y/N)\n")
            if playerInput== 'Y' or playerInput == 'y' or playerInput== 'N' or playerInput == 'n':
              break
            else:
                    print("Please enter Y or N")
        if playerInput == "Y" or playerInput == "y": 
            print("You get out of bed and put on your armor.\n")
        #Quest 1 option 2
            print("You encounter a castle.\n")

        

            while True:
                playerInput = input("Do you enter? (Y/N)\n")
                if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
                    break
                else:
                        print("Please enter Y or N")

            
            
            if playerInput == "Y" or playerInput == "y":
                print("You find a sleeping beast.")
        
                while True:
                    playerInput = input("Do you fight? (Y/N)\n")
                    if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
                        break
                    else:
                        print("Please enter Y or N")
                
                if playerInput == "Y" or playerInput == "y":
                    print("You awaken the beast and get the upperhand, eventually you slay the beast and walk out the castle with damaged armor.")
                    print("NORMAL END")
                    
                else: 
                    print("You sneak around the beast and steal it's treasure. You escape without any harm.")
                    print("RICH ENDING")
             
            else:
                print("You decide to go home.")
                print("QUITTERS END")            #
        else:
            print("You sleep the entire quest off.\n LAZY END.\n")
          

            
            
              
   
    
#Quest 2 introduction
    if userChoice == '2':
        print("You are sleeping outside.\n")
        #Quest  Introduction
        while True:
            playerInput = input("Do you wake up? (Y/N)\n")
            if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
              break
            else:
                    print("Please enter Y or N")

        if playerInput == "Y" or playerInput == "y": 
            print("You get off the floor and put on your armor.\n")
         #Quest 1 option 2
            print("A sandstorm approaches your location at rapid speeds\n")
        
            while True: 
                playerInput = input("Do you dig underground? (Y/N)\n")
                if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
                        break
                else: 
                     print("Please enter Y or X")
            if playerInput == "Y" or playerInput == "y": 
                print("You hide underground.")
            
        
                while True:
                    playerInput = input("Do you resurface? (Y/N)\n")
                    if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
                        break
                    else:
                        print("Please enter Y or N")


                if playerInput == "Y" or playerInput == "y":
                    print("You resurface and get swept away by the storm eventually thrown far away from your home forever.")
                    print("BAD END")
                    
                else: 
                        print("You decide to stay undrground and eventually find diamonds and crystals to sell for later use.")
                        print("RICH ENDING")
            else:
                    print("You get blown away by the storm and die.")
                    print("QUITTERS END")
        else:
                print("You slept through the whole storm unharmed.\n LAZY END.\n")
                   
       

        #Restarting from beginning
    while True:
                playerInput = input("Would you like to start over? (Y/N)\n")
                if playerInput== 'Y' or playerInput == 'y'or playerInput== 'N' or playerInput == 'n':
                    break
                else:
                    print("Please enter Y or N")
    if playerInput == "Y" or playerInput == "y": 
            print("Resetting...\n")
    else:
        print("Game over\n")
        break


