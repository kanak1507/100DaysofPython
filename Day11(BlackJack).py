import random
from art import logo
print(logo)
player1 = "Nisha"
comp = "Computer"
def deal_cards():
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card
def calculate_score(hand):
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)
    return score

def winning(p_score,c_score):
    if p_score > 21:
        winner = comp
    elif c_score > 21:
        winner = player1
    elif p_score == c_score:
        winner = "Tie"
    elif p_score > c_score:
        winner = player1
    else:
        winner = comp
    return winner
def result(player1_cards,player1_score,comp_cards,comp_score,winner):
    print(f"{player1}'s final hand: {player1_cards}, score: {player1_score}")
    print(f"{comp}'s final hand: {comp_cards}, score: {comp_score}")
    if winner == "Tie":
        print("It's a tie")
    else:
        print(f"The winner is {winner}")
def blackjack():
    contd = True
    while contd == True:
        player1_cards = []
        comp_cards = []
        for _ in range(2): #we use _ when we simply want to iterate something
            player1_cards.append(deal_cards())
            comp_cards.append(deal_cards())
        comp_score = calculate_score(comp_cards)
        player1_score = calculate_score(player1_cards)
        print(f"Computer's first card: {comp_cards[0]}")
        print(f"{player1}'s cards: {player1_cards}")
        print(f"{player1}'s score: {player1_score}")
        while player1_score < 21:
            additional_input = input("Would you like to HIT - 'yes' or STAND - 'no' ? ").lower()
            if additional_input == "yes" or additional_input == "y"or additional_input =="yeah":
                player1_cards.append(deal_cards())
                player1_score = calculate_score(player1_cards)
                print(f"{player1}'s cards: {player1_cards}")
                print(f"{player1}'s score: {player1_score}")
            elif additional_input == "no" or additional_input == "n":
                break
            else:
                print("Please enter 'yes' or 'no'")
        if player1_score <= 21:
            while comp_score < 17:
                comp_cards.append(deal_cards())
                comp_score = calculate_score(comp_cards)

        result(player1_cards,player1_score,comp_cards,comp_score,winning(player1_score,comp_score))
        while True:
            play_again = input("Do you want to play again? 'Yes' or 'No'? ").lower()
            if play_again in ["yes", "y", "yeah"]:
                contd = True
                break
            elif play_again in ["no", "n"]:
                contd = False
                print("Thanks for playing!")
                break
            else:
                print("Please enter 'yes' or 'no'.")

blackjack()
