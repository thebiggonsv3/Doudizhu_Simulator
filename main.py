import csv
import random


def has_four_of_a_kind(hand):
    for card in set(hand):
        if hand.count(card) == 4:
            return True
    return False


# Ask the user for the number of simulations to run
value = int(input("How many simulations do you want to run?\n"))

count = 0
while count < value:
    P1 = []
    P2 = []
    Landlord = []
    LandPile = []

    Pile = [
        "A", "A", "A", "A",
        "2", "2", "2", "2",
        "3", "3", "3", "3",
        "4", "4", "4", "4",
        "5", "5", "5", "5",
        "6", "6", "6", "6",
        "7", "7", "7", "7",
        "8", "8", "8", "8",
        "9", "9", "9", "9",
        "10", "10", "10", "10",
        "J", "J", "J", "J",
        "Q", "Q", "Q", "Q",
        "K", "K", "K", "K",
        "Joker1", "Joker2",
    ]

    random.shuffle(Pile)

    # Assign cards to each player
    for _ in range(17):
        P1.append(Pile.pop())
        P2.append(Pile.pop())
        Landlord.append(Pile.pop())

    # Assign cards to the prize pile
    for _ in range(3):
        LandPile.append(Pile.pop())

    four_of_a_kind = has_four_of_a_kind(P1)

    file_exists = False
    try:
        with open("SimulationResults.csv", "r") as file:
            file_exists = True
    except FileNotFoundError:
        pass

    # Save data to CSV
    with open("SimulationResults.csv", "a", newline="") as csvfile:
        writer = csv.writer(csvfile)

        if not file_exists:
            writer.writerow(["P1 Hand", "Four of a Kind"])

        writer.writerow([", ".join(P1), four_of_a_kind])

    count += 1
