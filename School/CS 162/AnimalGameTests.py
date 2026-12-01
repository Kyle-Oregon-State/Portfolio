# Author: Kyle Parker
# GitHub username: Kyle-Oregon-State
# Date: 12/7/2025
# Description: Contains unit tests for the methods defined in AnimalGame.py

import unittest
import AnimalGame


class TestAnimalGame(unittest.TestCase):
    """ Contains unit tests for classes and methods defined in the file AnimalGame.py """

    def test_valid_distance(self):
        """ Tests that pieces are moving the correct distance """
        board1 = AnimalGame.AnimalGame()

        # checks Okapi movement
        board1.make_move("a1", "a5")
        self.assertIn(("a",5), board1.get_board())

        # checks Wombat movement
        board1.make_move("b7", "a6")
        self.assertIn(("a",6), board1.get_board())

        # checks kinkajou movement
        board1.make_move("c1", "f4")
        self.assertIn(("f",4), board1.get_board())

        # checks cuttlefish movement
        board1.make_move("d7", "b5")
        self.assertIn(("b",5), board1.get_board())

        # checks alt-movement (ex. Okapi moving 1 diagonal instead of 4 orthogonally)
        board1.make_move("g1", "f2")
        self.assertIn(("f",2), board1.get_board())

    def test_valid_direction(self):
        """ Tests that pieces are not moving diagonal distance in orthogonal direction or vice versa """
        board1 = AnimalGame.AnimalGame()

        # checks Okapi can't move 4 diagonally.
        self.assertFalse(board1.make_move("a1", "f5"))

        # checks Wombat can't move 2 spaces
        self.assertFalse(board1.make_move("b1", "b3"))

        # checks kinkajou can't move 3 orthogonally.
        self.assertFalse(board1.make_move("c1", "c4"))

    def test_sliding_blocked(self):
        """ Tests that sliding pieces are correctly blocked """
        board1 = AnimalGame.AnimalGame()

        # checks jump correctly works allowing movement over pieces using a kinkajou piece, and slide does not allow movement over pieces using Okapi
        board1.make_move("d1", "d2")    # moves a cuttlefish diagonally in front of a kinkajou
        board1.make_move("b7", "a6")    # moves a wombat piece in front of an Okapi
        board1.make_move("c1", "f4")    # moves kinkajou, if working correctly, over the cuttlefish in d2.
        self.assertIn(("f",4), board1.get_board())     # checks jumping move worked

        # checks that attempting to move a sliding pieces (an Okapi in this case) through another piece (a wombat in this case) does not work.
        self.assertFalse(board1.make_move("a7", "a3"))

    def test_capture(self):
        """ Tests that pieces are correctly captured, and that a side cannot capture their own pieces """
        board1 = AnimalGame.AnimalGame()
        self.assertFalse(board1.make_move("d1","c1"))    # checks that a piece cannot capture a piece from its own side.

        board1.make_move("a1", "a5")    # moves ame_okapi to a5
        board1.make_move("b7", "a6")    # moves tan_wombat to
        board1.make_move("c1", "f4")    # makes an arbitrary move to get turn back to tangerine
        board1.make_move("a6", "a5")    # should have tan_wombat capture ame_okapi at a5
        self.assertEqual(len(board1.get_board()), 13) # checks that capturing enemy pieces works by checking the number of elements in board1's dictionary correctly reduced by 1.

    def test_turn_order(self):
        """ Tests that turn order is working correctly"""
        board1 = AnimalGame.AnimalGame()
        self.assertEqual(board1.get_turn(), "AMETHYST")

        # makes a move and checks turn correctly changes
        board1.make_move("a1","a5")
        self.assertEqual(board1.get_turn(), "TANGERINE")

        # makes one more move and checks that turn correctly changes back to amethyst
        board1.make_move("b7","a6")
        self.assertEqual(board1.get_turn(), "AMETHYST")

    def test_get_game_state(self):
        """ Tests that get_game_state method is returning the correct values. """
        # Checks game state is correct when first creating a board
        board1 = AnimalGame.AnimalGame()
        self.assertEqual(board1.get_game_state(), "UNFINISHED")

        # makes moves until game state should be finished as a win for Amethyst, checks that game state is correctly changed to "AMETHYST_WON"
        board1.make_move("d1","d2")
        board1.make_move("d7","d6")
        board1.make_move("a1","a5")
        board1.make_move("d6","d5")
        board1.make_move("a5","d5")
        self.assertEqual(board1.get_game_state(), "AMETHYST_WON")

if __name__ == '__main__':
    unittest.main()