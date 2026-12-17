answer1 = input("You are now 3 years old. What do you want to beg your guardian to do today, the park or your guardian's choice? ")
if answer1 == "park":
    answer2 = input("Do you want to make friends? ")
    if answer2 == "yes":
        print("You make a friend who plays with you for hours, you don't want to say goodbye!")
    elif answer2 == "no":    
        print("You sit alone until your guardian buys you ice cream. It's a sad day besides the ice cream.")
    elif answer2 == "maybe":
        print("Aw, sorry, you waited too long deciding to play, all the other kids left.")
    elif answer2 == "no I hate people!":
        print("Yeah, me too buddy, me too.")
    else:
        print("Child, it's a straight answer, yes or no.")

elif answer1 == "guardian's choice":
    answer3 = input("Your guardian chose the mall, lucky you! A candy store catches your eye, but so does that play place. You can only pick one... ")
    if answer3 == "candy store":
        print ("Your guardian buys you a lolipop! It's a good day.")
    elif answer3 == "neither":
        print("Wow. This is... sad. You go home after 3 hours, no candy or play time. Should've made a clear choice, kid.")
    elif answer3 == "play place":
        answer4 = input("Wow! This is wonderful. Your guardian wants to you leave though... tantrum? ")
        if answer4 == "yes":
            print("Oh dear. You got punished in front of everyone! You sure learned your lesson...")
        elif answer4 == "no":
            print("Your guardian is very impressed with your emotional skills! They buy you a lolipop from that candy store you saw earlier!")
        else:    
            print("Throw a tantrum or not? We need a clear choice, buddy.")
    else: 
        print("Please! Pick an answer, child. This is just sad.")

else:
    print("Please pick the park or your guardian's choice.")