import random
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
player1 = "Nisha"
comp = "Computer"
player1_cards = []
player1_score = 0
comp_score = 0
comp_cards = []
def calculate_score(hand):
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)
    return score
for _ in range(2): #we use _ when we simply want to iterate something
    player1_cards.append(random.choice(cards))
    comp_cards.append(random.choice(cards))
comp_score = calculate_score(comp_cards)
player1_score = calculate_score(player1_cards)
print(f"Computer's first card: {comp_cards[0]}")
print(f"Nisha's cards: {player1_cards}")
print(f"Nisha's score: {player1_score}")
while player1_score < 21:
    additional_input = input("Would you like to HIT - 'yes' or STAND - 'no' ? ").lower()
    if additional_input == "yes":
        player1_cards.append(random.choice(cards))
        player1_score = calculate_score(player1_cards)
        print(f"Nisha's cards: {player1_cards}")
        print(f"Nisha's score: {player1_score}")
    elif additional_input == "no":
        break
    else:
        print("Please enter 'yes' or 'no'")
if player1_score <= 21:
    while comp_score < 17:
        comp_cards.append(random.choice(cards))
        comp_score = calculate_score(comp_cards)
if player1_score > 21:
    winner = comp
elif comp_score > 21:
    winner = player1
elif player1_score == comp_score:
    winner = "Tie"
elif player1_score > comp_score:
    winner = player1
else:
    winner = comp

print(f"Nisha's final hand: {player1_cards}, score: {player1_score}")
print(f"{comp}'s final hand: {comp_cards}, score: {comp_score}")
if winner == "Tie":
    print("It's a tie")
else:
    print(f"The winner is {winner}")
