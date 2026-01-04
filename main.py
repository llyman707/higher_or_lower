# pull random dictionary from list
# print random dictionary for A and B
# ask user who has more followers
# if statement comparing follower_count in dictionary a vs b and determine correct answer
# while loop if user got correct answer continue playing, else end game
# count score based on how many loops and print final score at end game
# making account at position B become the next account at position A
from art import logo, vs
from game_data import data
import random

game_count = 0

def game():
    print(logo)
    continue_game = True
    a = random.choice(data)
    b = random.choice(data)
    while continue_game:  
        print(a['name'])
        print(vs)
        print(b['name'])    
        guess = input("Who has more followers? Type 'A' or 'B': ")
        
        global game_count
        game_count += 1

        if guess == 'A' and a['follower_count'] > b['follower_count']:
            print("You are Correct!")
            print(f"Your Game Count is {game_count}")
            b = random.choice(data)
        elif guess == 'B' and a['follower_count'] < b['follower_count']:
            print("You are Correct!")
            print(f"Your Game Count is {game_count}")
            a = b
            b = random.choice(data)
        elif a['follower_count'] == b['follower_count']:
            print("You are Correct!")
            print(f"Your Game Count is {game_count}")
            a = b
            b = random.choice(data)
        else: 
            print("You Lose")
            game_count -= 1
            print(f"Your Final Game Count is {game_count}")
            continue_game = False
            
game()      

