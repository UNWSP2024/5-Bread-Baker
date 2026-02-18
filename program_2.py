# Name: Ariana Fafach
# Date: 2/18/2026
# Title: Program #2: Math Quiz


# Program #2: Math Quiz
# Write a program that gives simple math quizzes.  The program should display two random numbers to be added, such as

#     247

# + 129

# ------

# The program should allow the student to enter the answer.  
# If the answer is correct, a message of congratulations should be displayed.  
# If the answer is incorrect a message showing the correct answer should be displayed.  
# The program must use a function that accomplishes part of the needed tasks.




# Function chooses two random numbers between 1 and 1000
def get_random_number():
    import random
    first_number = random.randint(1,1000)     # Choose first number
    print(f"  {first_number}")          # print first number

    second_number = random.randint(1,1000)     # Choose second number
    print(f"+ {second_number}")         # Print second number
    print("------")                     # Print line underneath the numbers
    
    return first_number, second_number          # Return both variables

first_number, second_number = get_random_number()       # Set both variables equal to their values

correct_answer = first_number + second_number           # Find the value of the correct answer

answer = int(input("Enter the answer to the above problem:  "))        # Get the user's answer

# Function checks user's answer and displays a message telling them whether their answer was correct or not
def check_answer():
    if answer == correct_answer:                        # check user's answer
        print("Great job, your answer is correct!")     # Print message if answer is correct
    elif answer != correct_answer:
        print(f"Sorry, your answer is incorrect. The correct answer is {correct_answer:,}")     # Print different message if the user's answer is incorrect
check_answer()                                        # Call check_answer function