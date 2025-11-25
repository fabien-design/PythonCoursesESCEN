import copy
import random
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

class tictactoe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.bot_player = 'O'

    def copyBoard(self):
        newBoard = tictactoe()
        newBoard.board = copy.deepcopy(self.board)
        newBoard.current_player = self.current_player
        newBoard.bot_player = self.bot_player
        return newBoard

    
    def possible_moves(self):
        moves = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == ' ':
                    moves.append((i, j))
        return moves

    def print_board(self):
        move_count = 9 - len(self.possible_moves())
        print(f"Move: {move_count}")
        for row in self.board:
            print('|'.join(row))
            print('-' * 5)

    def make_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False

    def check_winner(self):
        # Check all possible winners (X or O)
        for player in ['X', 'O']:
            # Check rows and columns
            for i in range(3):
                if all(self.board[i][j] == player for j in range(3)) or \
                   all(self.board[j][i] == player for j in range(3)):
                    return player
            # Check diagonals
            if all(self.board[i][i] == player for i in range(3)) or \
               all(self.board[i][2 - i] == player for i in range(3)):
                return player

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
                return board.check_winner()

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
                if winner == self.current_player and self.current_player == self.bot_player:
                    victories += 1

            stats[move] = victories / simulations
            if stats[move] > best_score:
                best_score = stats[move]
                best_move = move
        
        print(f"\nStatistiques pour chaque coup :")
        for action, score in stats.items():
            print(f"  Position {action}: {score*100:.1f}% de victoires")
        
        return best_move

    def evaluate(self, winner):
        if(winner == self.bot_player):     
            return +100 
        elif(winner == 'tie'):                      
             return 0
        else:
            return -100 

    def MiniMax(self, is_maximizing, alpha=-float('inf'), beta=float('inf'), return_path=False):
        # Base case: check if the game is over
        winner = self.check_winner()
        if winner is not None:
            score = self.evaluate(winner)
            if return_path:
                return score, []
            return score

        moves = self.possible_moves()

        if is_maximizing:
            # Bot's turn - maximize score
            best_score = -float('inf')
            best_path = []
            for move in moves:
                board = self.copyBoard()
                board.make_move(move[0], move[1])
                board.switch_player()

                if return_path:
                    score, path = board.MiniMax(False, alpha, beta, True)
                    if score > best_score:
                        best_score = score
                        best_path = [move] + path
                else:
                    score = board.MiniMax(False, alpha, beta, False)
                    best_score = max(best_score, score)

                alpha = max(alpha, score)
                if beta <= alpha:
                    break

            if return_path:
                return best_score, best_path
            return best_score
        else:
            # Opponent's turn - minimize score
            best_score = float('inf')
            best_path = []
            for move in moves:
                board = self.copyBoard()
                board.make_move(move[0], move[1])
                board.switch_player()

                if return_path:
                    score, path = board.MiniMax(True, alpha, beta, True)
                    if score < best_score:
                        best_score = score
                        best_path = [move] + path
                else:
                    score = board.MiniMax(True, alpha, beta, False)
                    best_score = min(best_score, score)

                beta = min(beta, score)
                if beta <= alpha:
                    break

            if return_path:
                return best_score, best_path
            return best_score

    def find_best_move_minimax(self, return_sequence=False):
        best_move = None
        best_score = -float('inf')
        best_sequence = []
        alpha = -float('inf')
        beta = float('inf')

        for move in self.possible_moves():
            board = self.copyBoard()
            board.make_move(move[0], move[1])
            board.switch_player()
            score, path = board.MiniMax(False, alpha, beta, return_path=True)

            if score > best_score:
                best_score = score
                best_move = move
                best_sequence = [move] + path

            alpha = max(alpha, score)

        if return_sequence:
            return best_move, best_score, best_sequence
        return best_move

    def build_tree(self, is_maximizing, depth=0, max_depth=3, last_move=None, alpha=-float('inf'), beta=float('inf')):
        winner = self.check_winner()

        # Le joueur qui vient de jouer ce noeud
        # (racine = personne n’a joué, donc None)
        played_by = None
        if last_move is not None:
            played_by = 'O' if not is_maximizing else 'X'
            # Explication :
            # is_maximizing indique QUI va jouer AU PROCHAIN noeud.
            # Donc celui qui vient de jouer est l'inverse.

        node = {
            'board': [row[:] for row in self.board],
            'score': None,
            'is_maximizing': is_maximizing,  # Qui va jouer ensuite
            'played_by': played_by,          # Qui vient de jouer ici
            'depth': depth,
            'children': [],
            'move': last_move,
            'pruned': False
        }

        # terminal node
        if winner is not None:
            node['score'] = self.evaluate(winner)
            return node

        if depth >= max_depth:
            node['score'] = 0
            return node

        moves = self.possible_moves()

        if is_maximizing:   # BOT veut maximiser
            best_score = -float('inf')
            for move in moves:

                board = self.copyBoard()
                board.make_move(move[0], move[1])

                child = board.build_tree(False, depth + 1, max_depth, move, alpha, beta)
                node['children'].append(child)

                best_score = max(best_score, child['score'])
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    # pruning
                    break

            node['score'] = best_score

        else:   # PLAYER veut minimiser
            best_score = float('inf')
            for move in moves:

                board = self.copyBoard()
                board.make_move(move[0], move[1])
                # ❗ PAS DE switch_player()

                child = board.build_tree(True, depth + 1, max_depth, move, alpha, beta)
                node['children'].append(child)

                best_score = min(best_score, child['score'])
                beta = min(beta, best_score)

                if beta <= alpha:
                    # pruning
                    break

            node['score'] = best_score

        return node



    def visualize_tree(self, filename='minimax_tree.png', max_depth=3):
        """Generate a visual representation of the minimax tree"""
        tree = self.build_tree(True, max_depth=max_depth)

        # Calculate tree width (max nodes at any level)
        def count_max_width(node, depth=0, level_counts=None):
            if level_counts is None:
                level_counts = {}
            level_counts[depth] = level_counts.get(depth, 0) + 1
            for child in node['children']:
                count_max_width(child, depth + 1, level_counts)
            return max(level_counts.values()) if level_counts else 1

        max_width = count_max_width(tree)

        # Calculate figure size dynamically based on tree width
        # Minimum 3 units per node + 1 unit padding between nodes
        node_width = 4
        padding = 1
        total_width = max(20, max_width * (node_width + padding))
        fig_width = min(total_width, 200)  # Cap at 200 inches

        # Adjust height based on depth
        fig_height = min(16, 12 + max_depth * 0.5)
        _, ax = plt.subplots(figsize=(fig_width, fig_height))
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')

        # Calculate minimum node box width based on tree width
        min_box_width = max(1.5, 100 / (max_width * 1.5))

        def draw_node(node, x, y, width, parent_x=None, parent_y=None):
            # Draw connection to parent
            if parent_x is not None:
                ax.plot([parent_x, x], [parent_y, y], 'k-', linewidth=0.5, zorder=1)

            # Determine who played to reach this node
            if node['depth'] == 0:
                if node['is_maximizing']:
                    color = '#90EE90'
                    player_label = 'Bot (O) à jouer'
                else:
                    color = '#FFB6C1'
                    player_label = 'Adversaire (X) à jouer'
            else:
                # The player who just played is the OPPOSITE of who is about to play
                # If is_maximizing is True, it means the bot will play next, so the adversary just played
                # If is_maximizing is False, it means the adversary will play next, so the bot just played
                if node['is_maximizing']:
                    color = '#FFB6C1'
                    player_label = 'Adversaire (X)'
                else:
                    color = '#90EE90'
                    player_label = 'Bot (O)'

            # Calculate box size based on available width
            # Increased box size to accommodate the board display
            box_width = max(min_box_width * 1.5, width * 0.4)
            box_height = 6.0

            # Draw node box with special style for pruned nodes
            if node.get('pruned', False):
                edge_color = 'red'
                edge_width = 2
                line_style = '--'
            else:
                edge_color = 'black'
                edge_width = 1
                line_style = '-'

            box = FancyBboxPatch((x - box_width/2, y - box_height/2), box_width, box_height,
                                boxstyle="round,pad=0.05",
                                facecolor=color,
                                edgecolor=edge_color,
                                linewidth=edge_width,
                                linestyle=line_style,
                                zorder=2)
            ax.add_patch(box)

            # Add text with adaptive font size
            font_size = max(5, min(8, box_width * 0.8))

            if node.get('pruned', False):
                score_text = f"✂ Élagué\n{node['move']}"
                ax.text(x, y, score_text,
                       ha='center', va='center',
                       fontsize=font_size, fontweight='bold',
                       family='monospace',
                       zorder=3)
            else:
                # Create mini board visualization with better spacing
                if node['board']:
                    board_lines = []
                    for row in node['board']:
                        row_str = ' '.join([cell if cell != ' ' else '·' for cell in row])
                        board_lines.append(row_str)
                    board_display = '\n'.join(board_lines)

                    # Draw move position at very top (if available)
                    current_y = y + box_height/2 - 0.5
                    if node['move']:
                        ax.text(x, current_y, f"Coup: {node['move']}",
                               ha='center', va='top',
                               fontsize=font_size - 1, fontweight='bold',
                               zorder=3)
                        current_y -= 1.0

                    # Draw label
                    ax.text(x, current_y, player_label,
                           ha='center', va='top',
                           fontsize=font_size - 2,
                           zorder=3)

                    # Draw board in the middle
                    ax.text(x, y - 0.3, board_display,
                           ha='center', va='center',
                           fontsize=font_size + 1, fontweight='bold',
                           family='monospace',
                           zorder=3)

                    # Draw score at bottom
                    ax.text(x, y - box_height/2 + 0.8, f"Score: {node['score']}",
                           ha='center', va='bottom',
                           fontsize=font_size - 1, fontweight='bold',
                           zorder=3)
                else:
                    score_text = f"{player_label}\n"
                    if node['move']:
                        score_text += f"{node['move']}\n"
                    score_text += f"S:{node['score']}"
                    ax.text(x, y, score_text,
                           ha='center', va='center',
                           fontsize=font_size, fontweight='bold',
                           family='monospace',
                           zorder=3)

            # Draw children recursively
            if node['children']:
                num_children = len(node['children'])

                # Fixed minimum padding between boxes (absolute units)
                fixed_padding = 2.0  # Increased constant spacing between boxes

                # Calculate required width for all children with fixed padding
                total_required_width = (num_children * box_width) + ((num_children - 1) * fixed_padding)

                # If we don't have enough width, use available width with minimum padding
                if total_required_width > width:
                    min_padding = max(0.8, box_width * 0.2)
                    available_width = width - min_padding * (num_children - 1)
                    child_width = available_width / num_children if num_children > 0 else width
                    actual_padding = min_padding
                else:
                    # We have enough space, use the box_width and fixed padding
                    child_width = width / num_children
                    actual_padding = fixed_padding

                for i, child in enumerate(node['children']):
                    # Calculate position with guaranteed spacing
                    child_x = x - width/2 + child_width/2 + i * (child_width + actual_padding)
                    child_y = y - 20  # Increased vertical spacing for taller boxes
                    draw_node(child, child_x, child_y, child_width, x, y)

        # Start drawing from root
        draw_node(tree, 50, 95, 90)

        plt.title(f'Arbre de Décision Minimax - Tic-Tac-Toe (Profondeur: {max_depth})',
                 fontsize=16, fontweight='bold', pad=20)

        # Add legend
        bot_patch = mpatches.Patch(color='#90EE90', label='Bot (O) - Maximise le score')
        player_patch = mpatches.Patch(color='#FFB6C1', label='Adversaire (X) - Minimise le score')
        plt.legend(handles=[bot_patch, player_patch], loc='upper right', fontsize=10)

        plt.tight_layout()
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Tree visualization saved to {filename}")



if __name__ == '__main__':
    game = tictactoe()

    # Randomly choose who starts
    game.current_player = random.choice(['X', 'O'])
    if game.current_player == 'X':
        print("Le joueur X commence!")
    else:
        print("Le bot O commence!")
    print()

    while True:
        game.print_board()
        if game.current_player == 'X':
            row = int(input("Entrez la ligne (0-2) pour X: "))
            col = int(input("Entrez la colonne (0-2) pour X: "))
            if not game.make_move(row, col):
                print("Coup invalide. Réessayez.")
                continue
            # Generate tree visualization after player's move
            move_count = 9 - len(game.possible_moves())
            if move_count > 1:
                print(f"Génération de l'arbre de décision après le coup {move_count}...")
                game.visualize_tree(filename=f'minimax_tree_move_{move_count}.png', max_depth=10)
        else:
            print("L'IA réfléchit...")
            move, score, sequence = game.find_best_move_minimax(return_sequence=True)
            game.make_move(move[0], move[1])
            print(f"L'IA joue en position {move}")

            # Display the optimal sequence predicted by the bot
            if score == 100:
                print(f"✓ Le bot prévoit une VICTOIRE avec cette séquence optimale:")
            elif score == 0:
                print(f"≈ Le bot prévoit un MATCH NUL avec cette séquence optimale:")
            else:
                print(f"✗ Le bot prévoit une DÉFAITE (l'adversaire joue parfaitement):")

            # Display sequence with player labels
            print("   Séquence prévue:")
            for i, seq_move in enumerate(sequence):
                player = 'O' if i % 2 == 0 else 'X'
                print(f"   {i+1}. {player} joue en {seq_move}")
            print()

        if game.check_winner():
            game.print_board()
            if game.check_winner() == 'tie':
                print("Match nul!")
            else:
                print(f"Le joueur {game.current_player} a gagné!")
            break
        
        game.switch_player()

        if not game.possible_moves():
            game.print_board()
            print("Match nul!")
            break
