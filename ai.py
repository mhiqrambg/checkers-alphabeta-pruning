from board import Board
from copy import deepcopy
from random import choice
import time


class AI:
    def __init__(self, color):
        # 'color' is the color this AI will play with (B or W)
        self.color = color

        # Metrics tracking
        self.reset_metrics()

    def reset_metrics(self):
        """Reset all metrics counters"""
        self.minimax_nodes = 0
        self.minimax_time = 0
        self.alphabeta_nodes = 0
        self.alphabeta_time = 0
        self.alphabeta_pruning_count = 0

    def _print_board_state(self, board):
        """Print visual representation of the board with piece positions"""
        print("\nPOSISI BOARD (0-31 = kotak gelap tempat bidak):")
        print("Legend: [B]=Black, [W]=White, [b]=Black King, [w]=White King")
        print()

        # Create position to display mapping
        position_map = {}
        for pos in range(32):
            row = board.get_row_number(pos)
            col = board.get_col_number(pos)
            position_map[(row, col)] = pos

        # Create board display with piece symbols
        board_display = {}
        for i in range(32):
            board_display[i] = f"{i:2d}"  # Default: nomor posisi

        # Mark pieces on the board
        for piece in board.get_pieces():
            pos = int(piece.get_position())
            color = piece.get_color()
            is_king = piece.is_king()

            if is_king:
                symbol = "b" if color == "B" else "w"
            else:
                symbol = "B" if color == "B" else "W"

            board_display[pos] = f"[{symbol}]"

        # Print board in checkers layout (8x8)
        print("     0   1   2   3   4   5   6   7")
        print("   +---+---+---+---+---+---+---+---+")

        for row in range(8):
            print(f" {row} |", end="")
            for col in range(8):
                # Check if this (row, col) has a position number
                if (row, col) in position_map:
                    pos = position_map[(row, col)]
                    display = board_display[pos]
                    print(f"{display:^3}|", end="")
                else:
                    # Light square (no position)
                    print("   |", end="")
            print()
            print("   +---+---+---+---+---+---+---+---+")
        print()

    def minimax(self, current_board, is_maximizing, depth, turn):
        # Tries to find recursively the best value depending on which player is passed as an argument to the function
        self.minimax_nodes += 1  # Track node evaluation

        if depth == 0 or current_board.get_winner() is not None:
            return self.get_value(current_board)

        next_turn = "B" if turn == "W" else "W"
        board_color_up = current_board.get_color_up()
        current_pieces = current_board.get_pieces()
        piece_moves = list(
            map(
                lambda piece: (
                    piece.get_moves(current_board)
                    if piece.get_color() == turn
                    else []
                ),
                current_pieces,
            )
        )

        if is_maximizing:
            # A max player will attempt to get the highest value possible.
            maximum = -999
            for index, moves in enumerate(piece_moves):
                if not moves:
                    continue

                for move in moves:
                    aux_board = Board(deepcopy(current_pieces), board_color_up)
                    aux_board.move_piece(index, int(move["position"]))
                    maximum = max(
                        self.minimax(aux_board, False, depth - 1, next_turn), maximum
                    )

            return maximum
        else:
            # A min player will attempt to get the lowest value possible.
            minimum = 999
            for index, moves in enumerate(piece_moves):
                if not moves:
                    continue

                for move in moves:
                    aux_board = Board(deepcopy(current_pieces), board_color_up)
                    aux_board.move_piece(index, int(move["position"]))
                    minimum = min(
                        self.minimax(aux_board, True, depth - 1, next_turn), minimum
                    )

            return minimum

    def alphabeta(self, current_board, is_maximizing, depth, turn, alpha, beta):
        """Minimax with Alpha-Beta Pruning for optimization"""
        self.alphabeta_nodes += 1  # Track node evaluation

        if depth == 0 or current_board.get_winner() is not None:
            return self.get_value(current_board)

        next_turn = "B" if turn == "W" else "W"
        board_color_up = current_board.get_color_up()
        current_pieces = current_board.get_pieces()
        piece_moves = list(
            map(
                lambda piece: (
                    piece.get_moves(current_board)
                    if piece.get_color() == turn
                    else []
                ),
                current_pieces,
            )
        )

        if is_maximizing:
            # A max player will attempt to get the highest value possible.
            maximum = -999
            for index, moves in enumerate(piece_moves):
                if not moves:
                    continue

                for move in moves:
                    aux_board = Board(deepcopy(current_pieces), board_color_up)
                    aux_board.move_piece(index, int(move["position"]))
                    maximum = max(
                        self.alphabeta(
                            aux_board, False, depth - 1, next_turn, alpha, beta
                        ),
                        maximum,
                    )
                    alpha = max(alpha, maximum)

                    # Alpha-Beta Pruning
                    if beta <= alpha:
                        self.alphabeta_pruning_count += 1  # Track pruning
                        break

                # Check if we should break outer loop too
                if beta <= alpha:
                    break

            return maximum
        else:
            # A min player will attempt to get the lowest value possible.
            minimum = 999
            for index, moves in enumerate(piece_moves):
                if not moves:
                    continue

                for move in moves:
                    aux_board = Board(deepcopy(current_pieces), board_color_up)
                    aux_board.move_piece(index, int(move["position"]))
                    minimum = min(
                        self.alphabeta(
                            aux_board, True, depth - 1, next_turn, alpha, beta
                        ),
                        minimum,
                    )
                    beta = min(beta, minimum)

                    # Alpha-Beta Pruning
                    if beta <= alpha:
                        self.alphabeta_pruning_count += 1  # Track pruning
                        break

                # Check if we should break outer loop too
                if beta <= alpha:
                    break

            return minimum

    def get_move(self, current_board):
        # Receives a Board object, returns the move it finds best suited.
        # Now with Minimax vs Alpha-Beta comparison metrics

        print("\n" + "=" * 50)
        print("AI THINKING (Black's Turn)")
        print("=" * 50)

        # Print board layout
        self._print_board_state(current_board)

        # Reset metrics for this evaluation
        self.reset_metrics()

        board_color_up = current_board.get_color_up()
        current_pieces = current_board.get_pieces()
        next_turn = "W" if self.color == "B" else "B"
        player_pieces = list(
            map(
                lambda piece: piece if piece.get_color() == self.color else None,
                current_pieces,
            )
        )
        possible_moves = []

        for index, piece in enumerate(player_pieces):
            if not piece:
                continue

            for move in piece.get_moves(current_board):
                possible_moves.append({"piece": index, "move": move})

        # If any jump move is available, only jump moves can be made (checkers rule).
        jump_moves = list(
            filter(lambda move: move["move"]["eats_piece"], possible_moves)
        )

        if len(jump_moves) != 0:
            possible_moves = jump_moves
            print(f"Jump moves available: {len(jump_moves)} moves")
        else:
            print(f"Normal moves available: {len(possible_moves)} moves")

        print("\n" + "=" * 50)
        print("ALGORITHM COMPARISON")
        print("=" * 50)

        # ========== MINIMAX EVALUATION ==========
        print("\n[1] MINIMAX (No Pruning):")
        self.minimax_nodes = 0
        start_time = time.time()

        minimax_scores = []
        for move in possible_moves:
            aux_board = Board(deepcopy(current_pieces), board_color_up)
            aux_board.move_piece(move["piece"], int(move["move"]["position"]))
            score = self.minimax(aux_board, False, 2, next_turn)
            minimax_scores.append(score)

        self.minimax_time = (time.time() - start_time) * 1000  # Convert to ms

        minimax_best_score = max(minimax_scores)

        print(f"  Nodes evaluated: {self.minimax_nodes}")
        print(f"  Execution time: {self.minimax_time:.2f} ms")
        print(f"  Best score: {minimax_best_score}")

        # ========== ALPHA-BETA EVALUATION ==========
        print("\n[2] ALPHA-BETA PRUNING:")
        self.alphabeta_nodes = 0
        self.alphabeta_pruning_count = 0
        start_time = time.time()

        alphabeta_scores = []
        for move in possible_moves:
            aux_board = Board(deepcopy(current_pieces), board_color_up)
            aux_board.move_piece(move["piece"], int(move["move"]["position"]))
            score = self.alphabeta(aux_board, False, 2, next_turn, -999, 999)
            alphabeta_scores.append(score)

        self.alphabeta_time = (time.time() - start_time) * 1000  # Convert to ms

        alphabeta_best_score = max(alphabeta_scores)
        alphabeta_best_indices = [
            i for i, s in enumerate(alphabeta_scores) if s == alphabeta_best_score
        ]
        alphabeta_chosen = choice(alphabeta_best_indices)

        print(f"  Nodes evaluated: {self.alphabeta_nodes}")
        print(f"  Execution time: {self.alphabeta_time:.2f} ms")
        print(f"  Pruning count: {self.alphabeta_pruning_count}")
        print(f"  Best score: {alphabeta_best_score}")

        # ========== COMPARISON SUMMARY ==========
        print("\n" + "=" * 50)
        print("PERFORMANCE COMPARISON")
        print("=" * 50)
        node_reduction = (
            (self.minimax_nodes - self.alphabeta_nodes) / self.minimax_nodes
        ) * 100
        time_reduction = (
            (self.minimax_time - self.alphabeta_time) / self.minimax_time
        ) * 100

        print(
            f"Node reduction: {node_reduction:.1f}% ({self.minimax_nodes} -> {self.alphabeta_nodes})"
        )
        print(
            f"Time speedup: {time_reduction:.1f}% ({self.minimax_time:.2f}ms -> {self.alphabeta_time:.2f}ms)"
        )
        print(
            f"Same result: {'YES ✓' if minimax_best_score == alphabeta_best_score else 'NO ✗'}"
        )
        print("=" * 50 + "\n")

        # Use Alpha-Beta result (more efficient)
        move_chosen = possible_moves[alphabeta_chosen]
        pos_from = player_pieces[move_chosen["piece"]].get_position()
        pos_to = move_chosen["move"]["position"]
        print(f"AI chooses (Alpha-Beta): {pos_from} -> {pos_to}\n")

        return {
            "position_to": pos_to,
            "position_from": pos_from,
        }

    def get_value(self, board):
        # Receives a Board object, returns a value depending on which player won or which player has the most pieces on board.
        # The value is higher if the board benefits this AI and lower otherwise.
        board_pieces = board.get_pieces()

        if board.get_winner() is not None:
            if board_pieces[0].get_color() == self.color:
                return 2
            else:
                return -2

        total_pieces = len(board_pieces)
        player_pieces = len(
            list(filter(lambda piece: piece.get_color() == self.color, board_pieces))
        )
        opponent_pieces = total_pieces - player_pieces

        if player_pieces == opponent_pieces:
            return 0

        return 1 if player_pieces > opponent_pieces else -1

    def get_metrics_display(self):
        """Get formatted metrics for GUI display"""
        return {
            "minimax_nodes": self.minimax_nodes,
            "minimax_time": self.minimax_time,
            "alphabeta_nodes": self.alphabeta_nodes,
            "alphabeta_time": self.alphabeta_time,
            "alphabeta_pruning": self.alphabeta_pruning_count,
            "node_reduction": (
                (self.minimax_nodes - self.alphabeta_nodes) / self.minimax_nodes * 100
            )
            if self.minimax_nodes > 0
            else 0,
            "time_speedup": (
                (self.minimax_time - self.alphabeta_time) / self.minimax_time * 100
            )
            if self.minimax_time > 0
            else 0,
        }
