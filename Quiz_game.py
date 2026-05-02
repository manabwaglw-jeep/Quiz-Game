# Python quiz game
questions=("Who is  Pm of nepal:",
          "What is the capital city of Nepal:",
          "How many bones are there in a human body:",
          "Which is the most abundant gas in the atmosphere:")

options=(("A.Manab Wagle","B.Balen Shah","C.Shahruk Khan","D.Maddy"),
         ("A.Rome","B.Paris","C.Kathmandu","D.Moscow"),
         ("A.567","B.678","C.569","D.206"),                                    
         ("A.Nitrogen","B.Oxygen","C.Carbon-Dioxide","D.Hydrogen")
         )

 
answers=("B","C","D","A")
guesses=[]
question_num=0
score=0

for question in questions:
    print(question)
    for option in options[question_num]:
        print(option)        
    
    guess= input("Enter(A,B,C,D):").upper() # converts lowercase to uppercase
    guesses.append(guess)    # adds the user guess to the guess
    if guess not in ("A","B","C","D") :   
        print("Invalid option")
    elif guess == answers[question_num]:  # checks if the guess is equal to answer or not
     score +=1      # increases the score everytime the answer is correct
     print("Correct!")
    else:
        print("Incorrect!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1   # it increases the index of options
        
print(f"You scored {score} answers right!")


 