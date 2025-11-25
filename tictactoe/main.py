import copy
import random

class tictactoe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'

    def copyBoard(self):
        newBoard = tictactoe()
        newBoard.board = copy.deepcopy(self.board)
        newBoard.current_player = self.current_player
        return newBoard
    
    def possible_moves(self):
        moves = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == ' ':
                    moves.append((i, j))
        return moves

    def print_board(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * 5)

    def make_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False

    def check_winner(self):
        # Check rows and columns for current player
        for i in range(3):
            if all(self.board[i][j] == self.current_player for j in range(3)) or \
               all(self.board[j][i] == self.current_player for j in range(3)):
                return self.current_player
        # Check diagonals for current player
        if all(self.board[i][i] == self.current_player for i in range(3)) or \
           all(self.board[i][2 - i] == self.current_player for i in range(3)):
            return self.current_player

        # Check for tie (no empty spaces left)
        if not self.possible_moves():
            return 'tie'

        # Game still ongoing
        return None
    
    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def simulate_game(self):
        # Test all possible moves recursively to create a tree of possibilities
        board = self.copyBoard()
        while True:
            moves = board.possible_moves()
            if not moves:
                return None  # Draw
            move = random.choice(moves)
            board.make_move(move[0], move[1])
            board.switch_player()
            if board.check_winner():
                return board.current_player

    def find_best_move(self, simulations=1000):
        moves = self.possible_moves()
        best_move = None
        best_score = -1

        stats = {}

        for move in moves:
            victories = 0

            for _ in range(simulations):
                board = self.copyBoard()
                board.make_move(move[0], move[1])
                winner = board.simulate_game()
                if winner == self.current_player and self.current_player == 'O':
                    victories += 1

            stats[move] = victories / simulations
            if stats[move] > best_score:
                best_score = stats[move]
                best_move = move
        
        print(f"\nStatistiques pour chaque coup :")
        for action, score in stats.items():
            print(f"  Position {action}: {score*100:.1f}% de victoires")
        
        return best_move



if __name__ == '__main__':
    game = tictactoe()

    while True:
        game.print_board()
        if game.current_player == 'X':
            row = int(input("Entrez la ligne (0-2) pour X: "))
            col = int(input("Entrez la colonne (0-2) pour X: "))
            if not game.make_move(row, col):
                print("Coup invalide. Réessayez.")
                continue
        else:
            print("L'IA réfléchit...")
            move = game.find_best_move(simulations=1000)
            game.make_move(move[0], move[1])
            print(f"L'IA joue en position {move}")

        if game.check_winner():
            game.print_board()
            print(f"Le joueur {game.current_player} a gagné!")
            break
        
        game.switch_player()

        if not game.possible_moves():
            game.print_board()
            print("Match nul!")
            break
