"""Entry point for the Football OOP game.

Run this file directly to launch the application:
    python main.py
"""

from game import Game
#premier commentaire isma


def main() -> None:
    """Instantiate the Game controller and start the main loop."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
