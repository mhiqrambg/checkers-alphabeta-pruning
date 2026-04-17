# Checkers in Python

## About

From [Wikipedia](https://en.wikipedia.org/wiki/Draughts):

> Draughts or checkers is a group of strategy board games for two players which involve diagonal moves of uniform game pieces and mandatory captures by jumping over opponent pieces.

This project is based on [lucaskenji/python-checkers](https://github.com/lucaskenji/python-checkers), extended as a university assignment to implement and compare the **Alpha-Beta Pruning** algorithm against the original **Minimax** algorithm.

Built with Python and the [pygame](https://www.pygame.org/) module.

## What's New (vs. Original)

- **Alpha-Beta Pruning** — upgraded AI using alpha-beta pruning for faster and more efficient search
- **Algorithm Comparison** — metrics tracking (nodes evaluated, pruning count, execution time) for Minimax vs Alpha-Beta
- **Player Assistant** — real-time move recommendations with confidence levels (High / Medium / Low / Risky), toggled with `H`
- **Position Overlay** — display board position numbers in-game, toggled with `N`
- **Resizable Window** — the game window can be resized freely
- **uv support** — dependency management via `pyproject.toml` and `uv`

## Installation and Usage

### Using uv (recommended)

```bash
git clone https://github.com/mhiqrambg/checkers-alphabeta-pruning
cd checkers-alphabeta-pruning
uv sync
uv run python checkers.py <gamemode>
```

### Using pip

```bash
git clone https://github.com/mhiqrambg/checkers-alphabeta-pruning
cd python-checkers
pip install pygame
python checkers.py <gamemode>
```

Replace `<gamemode>` with:

- `cpu` — singleplayer (you vs. AI)
- `pvp` — local multiplayer (two players)

## Keyboard Shortcuts

| Key | Action                                      |
| --- | ------------------------------------------- |
| `H` | Toggle Player Assistant (move hints) ON/OFF |
| `N` | Toggle Position Numbers Overlay ON/OFF      |

## Example

![Screenshot of the game](assets/preview/screenshot.png)

## AI — Minimax & Alpha-Beta Pruning

The AI opponent uses the **Alpha-Beta Pruning** algorithm, an optimisation over classic Minimax. Both algorithms are implemented and can be compared:

- **Minimax**: Evaluates all possible moves up to a given depth
- **Alpha-Beta**: Prunes branches that cannot affect the final decision, significantly reducing nodes evaluated

In a nutshell, the AI simulates every possible outcome from the current board and assumes each player will always make the "best" move. Alpha-Beta achieves the same result as Minimax but visits far fewer nodes.

> See `ai.py` for implementation details and `test_algorithm_comparison.py` for benchmark results.

## Running Tests

```bash
pytest tests/
```

## Credits

- Original project: [lucaskenji/python-checkers](https://github.com/lucaskenji/python-checkers) by [@lucaskenji](https://github.com/lucaskenji)
- Extended for: _Tugas 3 — Algoritma Komputasi (Alpha-Beta Pruning)_
