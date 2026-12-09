import os
import time

# ================== TOOLS ==================
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ================== PLAYER ==================
class Player:
    def __init__(self):
        self.name = ""
        self.symbol = ""

    def choose_name(self):
        while True:
            name = input("Enter your name: ")
            if name.isalpha():
                self.name = name
                break
            print("Invalid name (letters only)")

    def choose_symbol(self):
        while True:
            symbol = input(f"{self.name}, choose symbol (single letter): ")
            if symbol.isalpha() and len(symbol) == 1:
                self.symbol = symbol.upper()
                break
            print("Invalid symbol")


# ================== MENU ==================
class Menu:
    def display(self):
        print("===== X - O GAME =====")
        print("1- Start Game")
        print("2- Quit")
        while True:
            choice = input("Enter choice: ")
            if choice in ("1", "2"):
                return choice
            print("Invalid choice")

    def restart_menu(self):
        print("\n1- Restart Game")
        print("2- Quit")
        while True:
            choice = input("Enter choice: ")
            if choice in ("1", "2"):
                return choice
            print("Invalid choice")


# ================== BOARD ==================
class Board:
    def __init__(self):
        self.reset_board()

    def reset_board(self):
        self.board = [str(i) for i in range(1, 10)]

    def display_board(self):
        for i in range(0, 9, 3):
            print(" | ".join(self.board[i:i+3]))
            if i < 6:
                print("-" * 9)

    def update_board(self, choice, symbol):
        if self.is_valid_move(choice):
            self.board[choice - 1] = symbol
            return True
        return False

    def is_valid_move(self, choice):
        return self.board[choice - 1].isdigit()


# ================== GAME ==================
class Game:
    def __init__(self):
        self.players = [Player(), Player()]
        self.board = Board()
        self.menu = Menu()
        self.current_player_index = 0

    def start(self):
        while True:
            clear_screen()
            choice = self.menu.display()

            if choice == "2":
                self.quit_game()
                break

            clear_screen()
            self.setup_players()
            self.play_game()

            choice = self.menu.restart_menu()
            if choice == "2":
                self.quit_game()
                break

    def setup_players(self):
        for player in self.players:
            player.choose_name()
            player.choose_symbol()
            clear_screen()

        self.board.reset_board()
        self.current_player_index = 0

    def play_game(self):
        while True:
            clear_screen()
            self.board.display_board()

            player = self.players[self.current_player_index]
            print(f"\n{player.name} ({player.symbol}) turn")

            move = input("Choose position (1-9): ")

            if not move.isdigit() or not (1 <= int(move) <= 9):
                print("Invalid input")
                time.sleep(1)
                continue

            move = int(move)

            if not self.board.update_board(move, player.symbol):
                print("Cell already taken")
                time.sleep(1)
                continue

            if self.check_win(player.symbol):
                clear_screen()
                self.board.display_board()
                print(f"\n🎉 {player.name} WINS!")
                break

            if self.check_draw():
                clear_screen()
                self.board.display_board()
                print("\n🤝 DRAW!")
                break

            self.switch_player()

    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index

    def check_win(self, symbol):
        win_combos = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for combo in win_combos:
            if all(self.board.board[i] == symbol for i in combo):
                return True
        return False

    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.board)

    def quit_game(self):
        print("\nThank you for playing ❤️")


# ================== RUN ==================
game = Game()
game.start()
