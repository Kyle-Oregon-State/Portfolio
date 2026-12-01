# Author: Kyle Parker
# GitHub username: Kyle-Oregon-State
# Date: 12/7/2025
# Description: Defines a class "AnimalGame" that allows playing an animal-themed board game.
# Has two sides/teams, Tangerine and Amethyst
# Game takes place on a 7x7 grid, columns labeled a-g and rows 1-7
# Has 4 different pieces with their own classes that have distinct movement types and distance moveable : okapi, wombat, kinkajou, cuttlefish

class Piece:
    """
    A parent class that represents a piece on the board.
    Piece parameters: column (a-g), row (1-7), and side ("AMETHYST" or "TANGERINE")
    Data Members: column, row, side, diag_distance = 1, cardinal_distance = 1, and movement_type = None
    """
    def __init__(self, column, row, side):
        """ Creates a new piece object at the specified column and row for the side specified (Amethyst or Tangerine) """
        self._column = column
        self._row = row
        self._side = side
        self._diag_distance = 1
        self._cardinal_distance = 1
        self._movement_type = None         # placeholder, used in child classes. Can be "sliding" or "Jumping"

    def __repr__(self):
        """ Returns a descriptive string about the piece instead of its location in memory """
        return f"{self._side} {self.__class__.__name__} at {self._column}{self._row}"

# get methods

    def get_column(self):
        """ Returns the column the piece is in. """
        return self._column
    def get_row(self):
        """ Returns the row the piece is in. """
        return self._row
    def get_side(self):
        """ Returns the side the piece belongs to. """
        return self._side
    def get_diag_distance(self):
        """ Returns the distance the piece can move diagonally. """
        return self._diag_distance
    def get_cardinal_distance(self):
        """ Returns the distance the piece can move cardinally. """
        return self._cardinal_distance
    def get_movement_type(self):
        """ Returns the movement type of the piece. """
        return self._movement_type

# set methods

    def set_column(self, new_column):
        """ sets the column position of the piece. """
        self._column = new_column
    def set_row(self, new_row):
        """ sets the row position of the piece. """
        self._row = new_row

# Okapi Piece subclass

class Okapi(Piece):
    """
    Represents an Okapi piece on the board.
    Inherits from Piece, changes cardinal_distance = 4 and movement_type = "sliding".
    """
    def __init__(self, column, row, side):
        super().__init__(column, row, side)
        self._cardinal_distance = 4
        self._movement_type = "sliding"

# Wombat Piece subclass

class Wombat(Piece):
    """
    Represents a Wombat piece on the board.
    Inherits from Piece, changes movement_type = "jumping".
    """
    def __init__(self, column, row, side):
        super().__init__(column, row, side)
        self._movement_type = "jumping"

# Kinkajou Piece subclass

class Kinkajou(Piece):
    """
    Represents a Kinkajou piece on the board.
    Inherits from Piece, changes diag_distance = 3 and movement_type = "jumping".
    """
    def __init__(self, column, row, side):
        super().__init__(column, row, side)
        self._diag_distance = 3
        self._movement_type = "jumping"

# Cuttlefish Piece subclass

class Cuttlefish(Piece):
    """
    Represents a Cuttlefish piece on the board.
    Inherits from Piece, changes diag_distance = 2 and movement_type = "sliding".
    """
    def __init__(self, column, row, side):
        super().__init__(column, row, side)
        self._diag_distance = 2
        self._movement_type = "sliding"

# user defined exceptions

class IllegalMoveError(Exception):
    """ user-defined exception for when a move attempted is illegal (does not follow rules for piece movement) """
    pass

class NoPieceHereError(Exception):
    """ user-defined exception raised when trying to move a piece from a location where no piece exists """
    pass

class GameHasEndedError(Exception):
    """ user-defined exception raised when trying to make a move after the game has ended """
    pass

# AnimalGame Class

class AnimalGame:
    """
    A class representing an abstract animal-themed board game
    Has two sides/teams, Tangerine and Amethyst. Takes place on a 7x7 grid, columns labeled a-g and rows 1-7.
    Amethyst starts along row 1, Tangerine along row 7.
    Needs to access pieces and all piece subclass.
    Both sides start with 2 Okapi, 2 Wombats, 2 Kinkajou and 1 Cuttlefish. Win by captured the opposing side's cuttlefish.
    Okapi start in columns a and g, Wombats in columns b and f, Kinkajou in columns c and e, Cuttlefish in column d.
    """

    def __init__(self):
        """ Creates a new AnimalGame object. """
        self._turn = "AMETHYST"
        self._game_state = "UNFINISHED"
        self._board = {}        # Will contain dictionary with keys being board location (column, row) and values being piece subclass objects.
        # Amethyst Pieces
        self._board[("a",1)] = Okapi("a",1,"AMETHYST")
        self._board[("g",1)] = Okapi("g", 1, "AMETHYST")
        self._board[("b",1)] = Wombat("b", 1, "AMETHYST")
        self._board[("f",1)] = Wombat("f", 1, "AMETHYST")
        self._board[("c",1)] = Kinkajou("c", 1, "AMETHYST")
        self._board[("e",1)] = Kinkajou("e", 1, "AMETHYST")
        self._board[("d",1)] = Cuttlefish("d", 1, "AMETHYST")
        # Tangerine Pieces
        self._board[("a",7)] = Okapi("a",7,"TANGERINE")
        self._board[("g",7)] = Okapi("g", 7, "TANGERINE")
        self._board[("b",7)] = Wombat("b", 7, "TANGERINE")
        self._board[("f",7)] = Wombat("f", 7, "TANGERINE")
        self._board[("c",7)] = Kinkajou("c", 7, "TANGERINE")
        self._board[("e",7)] = Kinkajou("e", 7, "TANGERINE")
        self._board[("d",7)] = Cuttlefish("d", 7, "TANGERINE")

# get methods

    def get_game_state(self):
        """ Returns the current game state, whether it is unfinished or one side has won. """
        return self._game_state
    def get_turn(self):
        """ Returns whose turn it is. """
        return self._turn
    def get_board(self):
        """ returns the dictionary _board, which has board locations as keys and piece objects as values."""
        return self._board

# swap turn method
    def swap_turn(self):
        """ Method that swaps turns. If current self._turn = AMETHYST, using swap_turn would make self._turn = TANGERINE """
        if self._turn == "AMETHYST":
            self._turn = "TANGERINE"
        else:
            self._turn = "AMETHYST"

# print methods

    def print_turn(self):
        """ prints the side whose turn it is. """
        print(self._turn)
    def print_board(self):
        """ prints the board and the location of any pieces """
        print(self._board)

# Move piece method

    def make_move(self, location, destination):
        """
        Moves a piece on the board from its location to a new destination if doing so is a legal move.
        location and destination parameters should be in format column (a-g) then row (1-7). ex "c2" or "d5"
        """
        try:        # Allows the inclusion of user defined exceptions for easier debugging and user experience
            if self._game_state != "UNFINISHED":        # checks first that the game isn't already over
                raise GameHasEndedError(f"Game has ended, {self._game_state}")
            current_column = location[0]
            current_row = int(location[1])
            current_position = (current_column, current_row)
            destination_column = destination[0]
            destination_row = int(destination[1])
            destination_position = (destination_column, destination_row)
            columns = "abcdefg"
            column_move_dist = abs(columns.index(current_column) - columns.index(destination_column))       # A variable that represents the distance between the current and target columns, especially useful to do mathematical operations as columns are usually a string
            row_move_dist = abs(current_row - destination_row)      # A variable that represents the distance between current and target rows

            # Piece exists Check
            if current_position not in self._board:
                raise NoPieceHereError("No Piece at given location")
            # Makes a variable that directly references the piece to avoid tons of dictionary lookups
            current_piece = self._board[current_position]

            # Basic Checks
            if (column_move_dist + row_move_dist) == 0:
                raise IllegalMoveError("Location is same as destination. Piece is already at destination.")
            if current_piece.get_side() != self._turn:         # Checks to make sure not moving a piece belonging to the other side
                raise IllegalMoveError("Piece at given location belongs to the other side")

            # Distance Checks
            if column_move_dist != 0 and row_move_dist != 0:
                # Distance check for diagonal movement
                if column_move_dist == row_move_dist:       # For diagonal movement, movement must be == for both row and column. Any other movement (ex. a1 -> b5) would be an illegal move (unless orthogonal/cardinal of course).
                    if column_move_dist > current_piece.get_diag_distance():
                        raise IllegalMoveError("Piece cannot move that far")
                else:
                    raise IllegalMoveError("Invalid movement. Piece may either move diagonally or orthogonally")
                # Check for jumping pieces
                if current_piece.get_movement_type() == "jumping" and column_move_dist != current_piece.get_diag_distance():
                    raise IllegalMoveError("Jumping pieces cannot move less than their maximum distance")
            else:
                # Distance check for cardinal/orthogonal movement
                if (column_move_dist + row_move_dist) > current_piece.get_cardinal_distance():
                    raise IllegalMoveError("Piece cannot move that far")
                # Check for jumping pieces
                if current_piece.get_movement_type() == "jumping" and (column_move_dist + row_move_dist) != current_piece.get_cardinal_distance():
                    raise IllegalMoveError("Jumping pieces cannot move less than their maximum distance")

            # Actual Movement Section
            # Moving pieces with the jumping movement type
            if current_piece.get_movement_type() == "jumping":
                if destination_position in self._board:
                    # If there is a piece at the destination, captures it if it belongs to the opposing side, otherwise raises IllegalMoveError.
                    if self._board[destination_position].get_side() != self._turn:
                        # checks if cuttlefish is the piece captured, if so updates game state as a win for the current side.
                        if self._board[destination_position].get_diag_distance() == 2:
                            self._game_state = f"{current_piece.get_side()}_WON"
                        del self._board[(destination_column, destination_row)]
                    else:
                        raise IllegalMoveError("Cannot make move, allied piece already at destination")
                # The move
                temp_piece = self._board[current_position]
                temp_piece.set_row(destination_row)
                temp_piece.set_column(destination_column)
                del self._board[current_position]
                self._board[destination_position] = temp_piece
                # Now that move has been made, swaps whose turn it is
                self.swap_turn()
                return True

            # Moving pieces with sliding movement type
            else:
                # Sliding movement piece moving diagonally
                if column_move_dist != 0 and row_move_dist != 0:
                    # checks whether to move up or down and left or right when looking for blocking pieces
                    if columns.index(current_column) < columns.index(destination_column):
                        column_increment = 1
                    else:
                        column_increment = -1
                    if current_row < destination_row:
                        row_increment = 1
                    else:
                        row_increment = -1
                    # Checks every position between current location and destination for pieces that would block movement.
                    for num in range(1, column_move_dist):
                        intermediate_column = columns.index(current_column) + (num * column_increment)
                        intermediate_row = current_row + (num * row_increment)
                        intermediate_position = (columns[intermediate_column], intermediate_row)
                        if intermediate_position in self._board:
                            raise IllegalMoveError(f"Piece movement blocked by another piece at {intermediate_position}")
                    # If there is a piece at the destination, captures it if it belongs to the opposing side, otherwise raises IllegalMoveError.
                    if destination_position in self._board:
                        if self._board[destination_position].get_side() != self._turn:
                            # checks if cuttlefish is the piece captured, if so updates game state as a win for the current side.
                            if self._board[destination_position].get_diag_distance() == 2:
                                self._game_state = f"{current_piece.get_side()}_WON"
                            del self._board[(destination_column, destination_row)]
                        else:
                            raise IllegalMoveError("Cannot make move, allied piece already at the destination")
                    # The move
                    temp_piece = self._board[current_position]
                    temp_piece.set_row(destination_row)
                    temp_piece.set_column(destination_column)
                    del self._board[current_position]
                    self._board[destination_position] = temp_piece
                    # Now that move has been made, swaps whose turn it is
                    self.swap_turn()
                    return True
                # Sliding movement piece moving Cardinally/Orthogonally
                else:
                    if column_move_dist != 0:
                        # checks whether to move up or down when looking for blocking pieces
                        if columns.index(current_column) < columns.index(destination_column):
                            increment = 1
                        else:
                            increment = -1
                        for num in range(1, column_move_dist):
                            intermediate_column = columns.index(current_column) + (num * increment)
                            intermediate_position = (columns[intermediate_column], current_row)
                            if intermediate_position in self._board:
                                raise IllegalMoveError(f"Piece movement blocked by another piece at {intermediate_position}")
                    else:
                        # checks whether to move left or right when looking for blocking pieces
                        if current_row < destination_row:
                            increment = 1
                        else:
                            increment = -1
                        # Checks every position between current location and destination for pieces that would block movement.
                        for num in range(1, row_move_dist):
                            intermediate_row = current_row + (num * increment)
                            intermediate_position = (current_column, intermediate_row)
                            if intermediate_position in self._board:
                                raise IllegalMoveError(f"Piece movement blocked by another piece at {intermediate_position}")
                    # If there is a piece at the destination, captures it if it belongs to the opposing side, otherwise raises IllegalMoveError.
                    if destination_position in self._board:
                        if self._board[destination_position].get_side() != self._turn:
                            # checks if cuttlefish is the piece captured, if so updates game state as a win for the current side.
                            if self._board[destination_position].get_diag_distance() == 2:
                                self._game_state = f"{current_piece.get_side()}_WON"
                            del self._board[(destination_column, destination_row)]
                        else:
                            raise IllegalMoveError("Cannot make move, allied piece already at destination")
                    # The move
                    temp_piece = self._board[current_position]
                    temp_piece.set_row(destination_row)
                    temp_piece.set_column(destination_column)
                    del self._board[current_position]
                    self._board[destination_position] = temp_piece
                    # Now that move has been made, swaps whose turn it is
                    self.swap_turn()
                    return True

        except (IllegalMoveError, NoPieceHereError, GameHasEndedError):         # Lets method return false when raising errors
            return False
