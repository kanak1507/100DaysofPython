from art import logo, vs
from game_data import data
import random
def format_data(account):
    account_name = account['name']
    account_desc = account['description']
    account_country = account['country']
    return f"{account_name} - a {account_desc} - from {account_country}"
def check(user_guess,a_followers,b_followers):
    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"
print(logo)
score = 0
play_game = True
'''First account of the game. It is picked before play() runs, then in
 each round it is copied into account_a and a fresh account_b is picked.'''
account_b = random.choice(data)
def play():
    global score
    global play_game
    global account_b
    account_a = account_b
    account_b = random.choice(data)
    while account_a == account_b:
        account_b = random.choice(data)
    print("Compare A:",format_data(account_a))
    print(vs)
    print("Against B:",format_data(account_b))
    guess = input("Enter your guess: ").lower()
    a_follower_count = account_a['follower_count']
    b_follower_count = account_b['follower_count']
    check_correct = check(guess,a_follower_count,b_follower_count)
    if check_correct:
        score += 1
        print(f"You Guessed Correct! Current Score: {score}")
    else:
        print(f"You Lose! Final Score: {score}")
        play_game = False
while play_game:
    play()
