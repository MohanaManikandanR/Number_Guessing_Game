import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import number_guessing_game as game


class GameTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.file_patch = patch.object(game, 'FILE', Path(self.temp.name) / 'history.csv')
        self.file_patch.start()
        self.addCleanup(self.file_patch.stop)
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)

    def test_invalid_input(self):
        with patch('builtins.input', side_effect=['abc', '0', '51', '25']):
            self.assertEqual(game.read_int('Guess: ', 1, 50), 25)
        self.assertEqual(self.output.getvalue().count('Enter an integer'), 3)

    def test_win_and_feedback(self):
        with patch.object(game.random, 'randint', return_value=25) as rng, patch('builtins.input', side_effect=['1', '20', '30', '25']):
            self.assertEqual(game.play_game(), {'difficulty': 'Easy', 'attempts': 3, 'won': 1})
            rng.assert_called_once_with(1, 50)
        self.assertIn('Too low!', self.output.getvalue())
        self.assertIn('Too high!', self.output.getvalue())

    def test_loss(self):
        with patch.object(game.random, 'randint', return_value=200), patch('builtins.input', side_effect=['3'] + ['1'] * 6):
            self.assertEqual(game.play_game(), {'difficulty': 'Hard', 'attempts': 6, 'won': 0})
        self.assertIn('The number was 200', self.output.getvalue())

    def test_medium_difficulty(self):
        with patch.object(game.random, 'randint', return_value=100) as rng, patch('builtins.input', side_effect=['2', '100']):
            self.assertEqual(game.play_game(), {'difficulty': 'Medium', 'attempts': 1, 'won': 1})
            rng.assert_called_once_with(1, 100)

    def test_empty_history(self):
        self.assertEqual(game.load_history(), [])
        game.show_statistics([])
        self.assertIn('No games played yet.', self.output.getvalue())

    def test_csv_persistence(self):
        records = [{'difficulty': 'Easy', 'attempts': 3, 'won': 1}, {'difficulty': 'Hard', 'attempts': 6, 'won': 0}]
        for record in records:
            game.save_result(record)
        self.assertEqual(game.load_history(), records)
        self.assertEqual(game.FILE.read_text().count('difficulty,attempts,won'), 1)

    def test_statistics(self):
        game.show_statistics([{'attempts': 2, 'won': 1}, {'attempts': 6, 'won': 0}])
        for expected in ['Total games: 2', 'Wins: 1', 'Losses: 1', 'Success rate: 50.00%', 'Average attempts (all games): 4.00', 'Best winning attempt count: 2']:
            self.assertIn(expected, self.output.getvalue())

    def test_no_wins(self):
        game.show_statistics([{'attempts': 6, 'won': 0}])
        self.assertIn('Best winning attempt count: N/A', self.output.getvalue())

    def test_invalid_history(self):
        game.FILE.write_text('difficulty,attempts,won\nEasy,0,1\n', encoding='utf-8')
        with self.assertRaises(ValueError):
            game.load_history()

    def test_main_menu(self):
        with patch.object(game.random, 'randint', return_value=25), patch('builtins.input', side_effect=['1', '1', '25', '2', '3']):
            game.main()
        self.assertEqual(len(game.load_history()), 1)
        self.assertIn('Success rate: 100.00%', self.output.getvalue())
        self.assertIn('Goodbye!', self.output.getvalue())


if __name__ == '__main__':
    unittest.main()
