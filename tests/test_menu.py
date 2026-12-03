from src.controller import board_launch
from src.controller import menu


def main():
    # Monkey patching!
    board_launch.main = lambda screen=None: None

    menu.main()


if __name__ == "__main__":
    main()
