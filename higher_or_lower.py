import random
from game_data import data
from art import logo, vs


# if statement comparing follower_count in dictionary a vs b and determine correct answer
# making account at position B become the next account at position A
def winning_answer(user_choice, a_account, b_account):
    if a_account > b_account:
        return user_choice == 'A'
       
    else:
        return user_choice == 'B'
       

# while loop if user got correct answer continue playing, else end game
# count score based on how many loops and print final score at end game
print(logo)
continue_game = True
score = 0 
b_account = random.choice(data)
# a_account = random.choice(data)
while continue_game:
    # pull random dictionary from list
    a_account = b_account
    b_account = random.choice(data)

    if a_account == b_account:
        b_account = random.choice(data)
        
    
    # print random dictionary for A and B
    print(f"Account A: {a_account}")
    print(vs)
    print(f"Account B: {b_account}")

    # ask user who has more followers
    guess = input("How has more followers? Select 'A' or 'B' ")

    print("\n" * 20)
    print(logo)

    a_follower_count = a_account["follower_count"]
    b_follower_count = b_account["follower_count"]

    is_correct = winning_answer(guess, a_follower_count, b_follower_count)
    
    if is_correct:
        score += 1
        print(f"Correct! Your current score is: {score}")
    else:
        print(f"Game Over, Your final score is: {score}")
        continue_game = False


