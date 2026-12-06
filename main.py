# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()


# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

vouels = ['A', 'E', 'I', 'O', 'U']
consonants = [
  'B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M',
  'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z'
]
def check_letter():
    letter = input('Enter a letter: \n')
    if letter.upper() in vouels: print(f'The letter {letter} is a vowel.')
    elif letter.upper() in consonants: print(f'The letter {letter} is a consonant.')
    else: print('Error')

# Call the function
check_letter()

# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    try:
        user_age = int(input('Please enter your age: \n'))
        if not user_age > 0 : print('Not a valid age')
        elif user_age > 17 : print('Yoa are eligible to vote') 
        else: print('You are NOT eligible to vote')
    except:
        print('please enter valid number')
# Call the function
check_voting_eligibility()

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    try:
        dog_age = int(input("Input a dog's age: \n"))
        if not dog_age > 0 : print("Not a valid age")
        elif dog_age == 1: print("The dog's age in dog years is 10") 
        elif dog_age == 2: print("The dog's age in dog years is 20")
        elif dog_age > 2: 
            in_human_years = ((dog_age -2) * 7) + 20
            print(f"The dog's age in dog years is {in_human_years}") 
    except:
            print('please enter valid number')
# Call the function
calculate_dog_years()

# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    is_cold = input('Is it cold? (yes/no) \n')
    is_rain = input('Is it cold? (yes/no) \n')

    if is_cold == 'yes' : is_cold = True 
    else: is_cold = False

    if is_rain == 'yes' : is_rain = True 
    else: is_rain = False

    if is_cold and is_rain : print('Wear a waterproof coat."')
    elif is_cold and not is_rain : print('Wear a warm coat.')
    elif not is_cold and is_rain : print('Carry an umbrella.')
    elif not is_cold and not is_rain : print('Wear light clothing.')
# Call the function
weather_advice()

# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.

def determine_season():
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jan', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    user_month = input('Enter the month of the year (Jan - Dec): \n').lower().capitalize()
    user_day = int(input('Enter the day of the month: \n'))

    if user_month not in months: user_month = input('Enter the month of the year (Jan - Dec): \n').lower().capitalize()
    else:
        index = months.index(user_month) + 1
        if index == 1 or index == 2 : print(f'{user_month} {user_day} is in Winter')
        elif index == 3 :
            if user_day <= 19 : print(f'{user_month} {user_day} is in Winter')
            else : print(f'{user_month} {user_day} is in Spring')
        elif index == 4 or index == 5: print(f'{user_month} {user_day} is in Spring')
        elif index == 6 :
            if user_day <= 20 : print(f'{user_month} {user_day} is in Spring')
            else : print(f'{user_month} {user_day} is in Summer')
        elif index == 7 or index == 8 : print(f'{user_month} {user_day} is in Summer')
        elif index == 9 :
            if user_day <= 21 : print(f'{user_month} {user_day} is in Summer')
            else : print(f'{user_month} {user_day} is in Fall')
        elif index == 10 or index == 11 : print(f'{user_month} {user_day} is in Fall')
        elif index == 12 :
            if user_day <= 20 : print(f'{user_month} {user_day} is in Fall')
            else : print(f'{user_month} {user_day} is in Winter')

# Call the function
determine_season()

# Exercise 6: Number Guessing Game
#
# Write a Python function named `guess_number` that allows a user to guess a predetermined number within a range.
#
# Requirements:
# - Set a fixed number as the target for guessing (e.g., 42).
# - Prompt the user to guess a number within a range (e.g., 1 to 100).
# - Allow the user to guess up to five times.
# - After each guess, use conditional statements with AND, OR, and NOT to give the user hints like:
#   - "Guess is too low" or "Guess is too high."
#   - "Last chance!" when they are on their fifth guess.
# - Print "Congratulations, you guessed correctly!" if they guess the number.
# - Print "Sorry, you failed to guess the number in five attempts." if they do not succeed.
#
# Hints:
# - Use a for loop with a range to limit guesses to five.
# - Use logical AND, OR, and NOT to check conditions and provide appropriate feedback.

def guess_number():
    number = 67
    i = 0

    while i < 6:
        if i == 4 : print('Last chance')
        elif i == 5: 
            print('-----------------------')
            print(f'You are out of guesses')
            print(f'The number is {number}')
            break

        user_number = int(input('Guess a number between 1 and 100 \n'))
        if user_number > 100 or user_number < 1: 
            print('Invalid Guess')
            continue
        else :
            if user_number == number : 
                print('You got it!')
                break
            elif user_number > number : print('Guess is too high.')
            else: print('Guess is too low.')
            i += 1
# Call the function
guess_number()
