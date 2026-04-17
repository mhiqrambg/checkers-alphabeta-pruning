import pygame as pg
from sys import exit
from pygame.locals import (
    RESIZABLE,
    QUIT,
    VIDEORESIZE,
    KEYDOWN,
    K_h,
    K_n,
    MOUSEBUTTONDOWN,
    MOUSEBUTTONUP,
    USEREVENT,
)
from game_control import GameControl
from player_assistant import PlayerAssistant


def main():
    # Main setup
    pg.init()
    FPS = 30
    PLAYER_COLOR = "W"

    # Initial window size - now resizable!
    window_width = 900
    window_height = 600
    min_width = 700
    min_height = 500

    display_surf = pg.display.set_mode((window_width, window_height), RESIZABLE)
    pg.display.set_caption("Checkers - Alpha-Beta Pruning Demo")
    fps_clock = pg.time.Clock()

    # Game components
    game_control = GameControl(PLAYER_COLOR)
    player_assistant = PlayerAssistant(PLAYER_COLOR)

    def get_scaled_layout(w: int, h: int):
        """Calculate responsive layout based on window size"""
        # Enforce minimum size
        w = max(w, min_width)
        h = max(h, min_height)

        # Board takes ~60% of width, info panel takes remaining
        board_area_width = int(w * 0.60)
        info_panel_x = board_area_width + 30

        # Scale fonts based on window size
        base_font_size = max(18, min(25, int(h / 24)))
        small_font_size = max(12, min(18, int(h / 33)))

        return {
            "width": w,
            "height": h,
            "board_scale": min(board_area_width / 500, h / 500),
            "info_x": info_panel_x,
            "main_font_size": base_font_size,
            "small_font_size": small_font_size,
            "turn_y": int(h * 0.04),
            "ai_suggest_y": int(h * 0.12),
            "winner_y": int(h * 0.25),
            "pos_numbers_y": int(h * 0.32),
            "metrics_y": int(h * 0.40),
        }

    # Initial layout and fonts
    layout = get_scaled_layout(window_width, window_height)
    main_font = pg.font.SysFont("Arial", layout["main_font_size"])
    small_font = pg.font.SysFont("Arial", layout["small_font_size"])

    while True:
        # GUI Rendering
        display_surf.fill((20, 20, 30))  # Dark blue-gray background
        game_control.draw_screen(display_surf)

        # === Turn Display ===
        turn_text = "White's turn" if game_control.get_turn() == "W" else "Black's turn"
        display_surf.blit(
            main_font.render(turn_text, True, (255, 255, 255)),
            (layout["info_x"], layout["turn_y"]),
        )

        # === Player Assistant (saat giliran player) ===
        if (
            game_control.get_turn() == PLAYER_COLOR
            and game_control.get_winner() is None
        ):
            try:
                player_assistant.get_recommendation(game_control.board)

                y = layout["ai_suggest_y"]
                display_surf.blit(
                    small_font.render("AI Suggestion:", True, (200, 200, 200)),
                    (layout["info_x"], y),
                )

                rec_text = player_assistant.get_display_text()
                color = (100, 255, 100) if player_assistant.enabled else (150, 150, 150)
                display_surf.blit(
                    small_font.render(rec_text, True, color), (layout["info_x"], y + 18)
                )

                conf_text = player_assistant.get_confidence_text()
                if conf_text:
                    display_surf.blit(
                        small_font.render(conf_text, True, (180, 180, 180)),
                        (layout["info_x"], y + 36),
                    )
            except Exception:
                display_surf.blit(
                    small_font.render("Assistant unavailable", True, (200, 100, 100)),
                    (layout["info_x"], layout["ai_suggest_y"]),
                )

        # === Winner Display ===
        if game_control.get_winner() is not None:
            winner_text = (
                "White wins!" if game_control.get_winner() == "W" else "Black wins!"
            )
            display_surf.blit(
                main_font.render(winner_text, True, (255, 255, 100)),
                (layout["info_x"], layout["winner_y"]),
            )

        # === Position Numbers Status ===
        pos_status = "ON" if game_control.board_draw.show_position_numbers else "OFF"
        pos_color = (
            (100, 255, 100)
            if game_control.board_draw.show_position_numbers
            else (150, 150, 150)
        )
        display_surf.blit(
            small_font.render(f"Pos #: {pos_status} (N)", True, pos_color),
            (layout["info_x"], layout["pos_numbers_y"]),
        )

        # === AI Algorithm Metrics ===
        ai_metrics = game_control.get_ai_metrics()
        if ai_metrics and ai_metrics["minimax_nodes"] > 0:
            y = layout["metrics_y"]

            display_surf.blit(
                main_font.render("Algorithm Stats:", True, (255, 200, 100)),
                (layout["info_x"], y),
            )
            y += 28

            # Minimax
            display_surf.blit(
                small_font.render("MINIMAX:", True, (200, 200, 200)),
                (layout["info_x"], y),
            )
            y += 18
            display_surf.blit(
                small_font.render(
                    f"  Nodes: {ai_metrics['minimax_nodes']}", True, (180, 180, 180)
                ),
                (layout["info_x"], y),
            )
            y += 16
            display_surf.blit(
                small_font.render(
                    f"  Time: {ai_metrics['minimax_time']:.1f}ms", True, (180, 180, 180)
                ),
                (layout["info_x"], y),
            )
            y += 20

            # Alpha-Beta
            display_surf.blit(
                small_font.render("ALPHA-BETA:", True, (100, 255, 100)),
                (layout["info_x"], y),
            )
            y += 18
            display_surf.blit(
                small_font.render(
                    f"  Nodes: {ai_metrics['alphabeta_nodes']}", True, (180, 180, 180)
                ),
                (layout["info_x"], y),
            )
            y += 16
            display_surf.blit(
                small_font.render(
                    f"  Time: {ai_metrics['alphabeta_time']:.1f}ms",
                    True,
                    (180, 180, 180),
                ),
                (layout["info_x"], y),
            )
            y += 16
            display_surf.blit(
                small_font.render(
                    f"  Pruned: {ai_metrics['alphabeta_pruning']}",
                    True,
                    (180, 180, 180),
                ),
                (layout["info_x"], y),
            )
            y += 20

            # Improvement
            display_surf.blit(
                small_font.render("IMPROVEMENT:", True, (255, 255, 100)),
                (layout["info_x"], y),
            )
            y += 18
            display_surf.blit(
                small_font.render(
                    f"  -{ai_metrics['node_reduction']:.1f}% nodes",
                    True,
                    (100, 255, 100),
                ),
                (layout["info_x"], y),
            )
            y += 16
            display_surf.blit(
                small_font.render(
                    f"  +{ai_metrics['time_speedup']:.1f}% speed", True, (100, 255, 100)
                ),
                (layout["info_x"], y),
            )

        # === Event Handling ===
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                return

            if event.type == VIDEORESIZE:
                # Handle window resize
                window_width = max(event.w, min_width)
                window_height = max(event.h, min_height)
                display_surf = pg.display.set_mode(
                    (window_width, window_height), RESIZABLE
                )

                # Recalculate layout
                layout = get_scaled_layout(window_width, window_height)
                main_font = pg.font.SysFont("Arial", layout["main_font_size"])
                small_font = pg.font.SysFont("Arial", layout["small_font_size"])

                print(f"Window resized to {window_width}x{window_height}")

            if event.type == KEYDOWN:
                if event.key == K_h:
                    enabled = player_assistant.toggle_assistant()
                    print(f"Player Assistant: {'ON' if enabled else 'OFF'}")

                if event.key == K_n:
                    enabled = game_control.board_draw.toggle_position_numbers()
                    print(f"Position Numbers: {'ON' if enabled else 'OFF'}")

            if event.type == MOUSEBUTTONDOWN:
                game_control.hold_piece(event.pos)

            if event.type == MOUSEBUTTONUP:
                game_control.release_piece()

                if game_control.get_turn() != PLAYER_COLOR:
                    pg.time.set_timer(USEREVENT, 400)

            if event.type == USEREVENT:
                if game_control.get_winner() is not None:
                    continue

                game_control.move_ai()

                if game_control.get_turn() == PLAYER_COLOR:
                    pg.time.set_timer(USEREVENT, 0)

        pg.display.update()
        fps_clock.tick(FPS)


if __name__ == "__main__":
    main()
    exit()
