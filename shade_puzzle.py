"""
    GridFlip puzzle
    Spencer M.
"""

import random

class Card:
    """
    Represents a card containing a randomly generated pattern of shaded 
    and unshaded squares.
    """
    # Tracks the next available card ID
    next_id = 1

    def __init__(self):
        """
        Generate a card with a unique ID, weighted dimensions, and a randomly 
        generated grid pattern.
        """
        # Assigns a unique ID to each card
        self.id = Card.next_id
        Card.next_id += 1

        # Randomly generates a card with dimensions (1x1 - 5x5)
        # Weighted probabilities are implemented, favoring smaller cards
        self.rows = random.choices([1, 2, 3, 4, 5], weights=[30, 30, 20, 10, 10])[0]
        self.cols = random.choices([1, 2, 3, 4, 5], weights=[30, 30, 20, 10, 10])[0]
        # Creates the card's pattern
        self.grid = self.generate_grid()

    def generate_grid(self):
        """
        Generate a grid of shaded and unshaded squares.

        Returns
        -------
        list
            A two-dimensional list containing Boolean values, where True
            represents a shaded square and False represents an unshaded square.
        """
        # Generates grid until at least one square is shaded
        while True:

            grid = []

            for r in range(self.rows):

                row = []

                for c in range(self.cols):
                # Randomly determines whether each square is shaded
                    row.append(random.choice([True, False]))

                grid.append(row)

            # Prevent cards that contain no shaded spaces
            if any(square for row in grid for square in row):
                return grid

    def display(self):
        """
        Display the card's pattern using symbols for shaded and unshaded
        squares.
        """
        # Prints cards using symbols instead of True or False values
        for row in self.grid:

            for square in row:

                if square:
                    print("%%%", end=" ")
                else:
                    print("[ ]", end=" ")

            print()

# Checks whether a card fits within the boundaries of the 10x10 board
def valid_placement(card, row, col):
    """
    Determine whether a card can be placed within the boundaries of the 10x10
    game board.

    Parameters
    ----------
    card : Card
        The card being placed.
    row : int
        The starting row position.
    col : int
        The starting column position.

    Returns
    -------
    bool
        True if the card fits within the board boundaries, otherwise False.
    """

    if row < 0 or col < 0:
        return False

    if row + card.rows > 10:
        return False

    if col + card.cols > 10:
        return False

    return True

# Displays all cards currently in the player's hand
def display_hand(hand):
    """
    Display all cards currently in the player's hand.

    Parameters
    ----------
    hand : list
        A list containing Card objects.
    """

    for i in range(len(hand)):

        print(f"\nCard {i + 1} (ID: {hand[i].id})")
        print(f"Size: {hand[i].rows} x {hand[i].cols}")

        hand[i].display()

# Replaces a selected card with a newly generated card
def draw_card(hand, card_num):
    """
    Replace a selected card with a newly generated card.

    Parameters
    ----------
    hand : list
        A list containing Card objects.
    card_num : int
        The index of the card to be replaced.
    """
    if 0 <= card_num < len(hand):
        hand.pop(card_num)
        hand.append(Card())

hand = []

for i in range(5):
    hand.append(Card())

display_hand(hand)
