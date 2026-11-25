"""
gridflip_classes.py
Orion Stiehm


This was just an idea I had for out project and wanted to take a look at it
"""
# Need some random to make board
import random

# Used to generate the full dict
class Grid:
    """
    Has an x and y of size and the grid which is either filled in or out
    """
    def __init__(self) -> None:
        self.grid: list[list[bool]] = [] # The main grid
        self.grid_x: int
        self.grid_y: int

    def print_grid(self) -> None:
        """
        Prints this grid out with 1 2 3, and A B C, cordinets
        """
        letters: list[str] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
                              "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
        print("  ", end = "")
        for i in range(0, self.grid_x): # Pritns the top set of letters
            print(f" {letters[i]} ", end = "")
        for i in range(0, self.grid_x): # Prints the rest of the grid
            if i + 1 < 10:
                print(f"\n{i + 1} ", end="")
            else:
                print(f"\n{i + 1}", end="")
            for e in range(0, self.grid_x):
                # Prints green if its filled in
                if self.grid[i][e] is True:
                    print("\x1b[5;30;42m X \x1b[0m", end="")
                # Else it will print red
                else:
                    print("\x1b[5;30;41m O \x1b[0m", end="")
        print("\n")

    def gen_grid(self, is_board: bool = False):
        """
        Sets up the grid with random x and y, unless it is the main board

        Parameters
        ----------
        is_board : bool, optional
            If it is the main board it will be a 10x10, by default False
        """
        self.grid_x = random.randint(1 + 9 * is_board, 7 + 3 * is_board)
        self.grid_y = random.randint(1 + 9 * is_board, 7 + 3 * is_board)
        self.grid = []
        total_true: int = 0 # Used to make the odds 50/50
        total_false: int = 0 # Also used for that
        i: int # For loop
        e: int # For loop
        grid_area: int = self.grid_x * self.grid_y
        # The double loop is to get a grid like naming of AA, FD, like coordinates
        for i in range(0, self.grid_y):
            self.grid.append([])
            for e in range(0, self.grid_x):
                # it has a probability that is (total trues needed minus the trues
                # so far) / (total - trues and falses so far
                self.grid[i].append(random.random() < float((grid_area // 2 -
                                            total_true) / (grid_area - total_false - total_true)))
                if self.grid[i][e] is True:
                    total_true += 1
                # Else it will print [ ]
                else:
                    total_false += 1

class Board(Grid):
    """
    Still a grid, but now it can be swaped and can count total true

    Parameters
    ----------
    Grid : Grid
        grid class
    """
    def total_true(self) -> int:
        """
        Counts total true in the grid

        Returns
        -------
        int
            total true
        """
        i: list[bool]
        e: bool
        total: int = 0
        for i in self.grid: # Adds one to total for every true
            for e in i:
                if e is True:
                    total += 1
        return total

    def flip_spot(self, row: int, column: int) -> None:
        """
        Flips a spot within the grid

        Parameters
        ----------
        row : int
            y position in the grid
        column : int
            x position in the grid
        """
        # Flips a spot by minus one to a bool (0 - 1 = -1 = true) (1 - 1 = 0 = false)
        self.grid[column][row] = bool(self.grid[column][row] - 1)


def print_hand(hand: list[Grid]) -> None:
    """
    Prints a list of grids all side by side

    Parameters
    ----------
    hand : list[Grid]
        The 5 grids that you have in your hand
    """
    letters: list[str] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
                          "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    grid: Grid
    print_line: int
    i: int
    for print_line in range(0, 10): # For evry horizontal line
        for grid in hand: # For every grid in hand
            if print_line == 0: # If you need to print the letters (Line 0)
                print("  ", end = "")
                for i in range(0, grid.grid_x): # From left to right
                    print(f" {letters[i]} ", end = "")
            elif print_line <= grid.grid_y:
                if print_line < 10:
                    print(f"{print_line} ", end="")
                else:
                    print(f"{print_line}", end="")
                for e in range(0, grid.grid_x): # From left to right
                    if grid.grid[print_line - 1][e] is True:
                        print("\x1b[5;30;42m X \x1b[0m", end="") # Prints green if filled
                    else:
                        print("\x1b[5;30;41m O \x1b[0m", end="") # Else it will print red
            else:
                print("   " * grid.grid_x + "  ", end = "")
            print("   ", end = "")
        print("")



if __name__ == "__main__":
    grid_1: Grid = Grid()
    grid_2: Grid = Grid()
    grid_3: Grid = Grid()
    grid_4: Grid = Grid()
    grid_5: Grid = Grid()
    board: Board = Board()
    hand: list[Grid] = [grid_1, grid_2, grid_3, grid_4, grid_5]
    board.gen_grid(True)
    board.print_grid()
    board.flip_spot(1,1)
    board.print_grid()
    print(board.total_true())
    for n in hand:
        n.gen_grid()
    print_hand(hand)
