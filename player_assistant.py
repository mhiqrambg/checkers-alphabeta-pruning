"""
Sistem rekomendasi move untuk player menggunakan algoritma AI
"""

from ai import AI
from board import Board
from copy import deepcopy


class PlayerAssistant:
    def __init__(self, player_color):
        """
        player_color: 'W' atau 'B' - warna player yang akan dibantu
        """
        self.player_color = player_color
        self.ai = AI(player_color)
        self.last_recommendation = None
        self.enabled = True
        self.last_board_state = None  # Cache untuk detect board change

    def toggle_assistant(self):
        """Toggle on/off assistant"""
        self.enabled = not self.enabled
        return self.enabled

    def _board_changed(self, board):
        """Check if board state has changed since last calculation"""
        current_state = str(
            [p.get_position() + p.get_color() for p in board.get_pieces()]
        )
        if current_state != self.last_board_state:
            self.last_board_state = current_state
            return True
        return False

    def get_recommendation(self, board, force_recalculate=False):
        """
        Analisis board dan return rekomendasi move terbaik
        Dengan caching untuk menghindari recalculation setiap frame

        Args:
            board: Current board state
            force_recalculate: Force recalculation even if board hasn't changed

        Returns:
            dict: {
                'position_from': str,
                'position_to': str,
                'score': int,
                'confidence': str  # 'High', 'Medium', 'Low'
            }
        """
        if not self.enabled:
            self.last_recommendation = None
            return None

        # Return cached recommendation if board hasn't changed
        if not force_recalculate and not self._board_changed(board):
            return self.last_recommendation

        # Suppress AI output untuk player assistant
        import sys
        from io import StringIO

        # Capture stdout untuk suppress AI thinking output
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        try:
            # Gunakan AI untuk hitung best move
            best_move = self.ai.get_move(board)

            # Evaluasi score dari move ini
            board_copy = Board(deepcopy(board.get_pieces()), board.get_color_up())

            # Cari index piece yang akan di-move
            piece_index = -1
            for idx, piece in enumerate(board_copy.get_pieces()):
                if piece.get_position() == best_move["position_from"]:
                    piece_index = idx
                    break

            # Simulate move dan hitung score
            if piece_index != -1:
                board_copy.move_piece(piece_index, int(best_move["position_to"]))
                score = self.ai.get_value(board_copy)
            else:
                score = 0

            # Tentukan confidence berdasarkan score
            if score >= 2:
                confidence = "High"
            elif score >= 1:
                confidence = "Medium"
            elif score > -1:
                confidence = "Low"
            else:
                confidence = "Risky"

            self.last_recommendation = {
                "position_from": best_move["position_from"],
                "position_to": best_move["position_to"],
                "score": score,
                "confidence": confidence,
            }

        finally:
            # Restore stdout
            sys.stdout = old_stdout

        return self.last_recommendation

    def get_display_text(self):
        """
        Format rekomendasi untuk ditampilkan di GUI
        """
        if not self.enabled:
            return "Assistant: OFF (Press H to enable)"

        if self.last_recommendation is None:
            return "Analyzing..."

        rec = self.last_recommendation
        return f"Move: {rec['position_from']} -> {rec['position_to']}"

    def get_confidence_text(self):
        """
        Return confidence level text
        """
        if not self.enabled or self.last_recommendation is None:
            return ""

        rec = self.last_recommendation
        return f"Confidence: {rec['confidence']} (Score: {rec['score']})"
