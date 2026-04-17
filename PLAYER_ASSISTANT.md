# Player Assistant System

## Overview
Sistem rekomendasi move untuk player yang menggunakan algoritma AI (Minimax) untuk memberikan saran langkah terbaik.

## Features

### 1. **Real-time Recommendation**
- Menampilkan saran move terbaik saat giliran player
- Evaluasi menggunakan algoritma Minimax (depth=2)
- Menampilkan confidence level berdasarkan score

### 2. **Confidence Levels**
- **High**: Score >= 2 (Move sangat baik, kemungkinan menang tinggi)
- **Medium**: Score >= 1 (Move bagus, posisi menguntungkan)
- **Low**: Score > -1 (Move acceptable, posisi netral)
- **Risky**: Score <= -1 (Move berisiko, posisi kurang menguntungkan)

### 3. **Toggle On/Off**
- Tekan **'H'** (Hint) untuk enable/disable assistant
- Status ditampilkan di console
- Saat OFF, tampilan berubah jadi "Assistant: OFF (Press H to enable)"

## Usage

### In-Game Display
```
┌─────────────┬──────────────────────┐
│             │ White's turn         │
│             │                      │
│   BOARD     │ AI Suggestion:       │
│  448x448    │ Move: 9 -> 4         │
│             │ Confidence: Medium   │
│             │                      │
└─────────────┴──────────────────────┘
```

### Keyboard Shortcuts
- **H**: Toggle Player Assistant ON/OFF
- **N**: Toggle Position Numbers Overlay ON/OFF

## Technical Details

### Files
- `player_assistant.py`: Core logic untuk recommendation system
- `checkers.py`: Integration dengan GUI
- `test_player_assistant.py`: Unit test untuk assistant

### Architecture
```python
PlayerAssistant
├── AI instance (menggunakan Minimax)
├── get_recommendation() -> Calculate best move
├── get_display_text() -> Format untuk GUI
├── get_confidence_text() -> Confidence info
└── toggle_assistant() -> Enable/disable
```

### Algorithm Flow
1. Player's turn detected
2. Assistant analyzes current board state
3. AI calculates best move using Minimax (depth=2)
4. Simulate move dan evaluate score
5. Determine confidence level
6. Display recommendation di GUI

## Example Output

### Console Output (from test):
```
Recommendation:
  Move: 9 -> 4
  Score: -1
  Confidence: Risky

Display text: Move: 9 -> 4
Confidence text: Confidence: Risky (Score: -1)
```

### GUI Display:
- **Line 1**: "AI Suggestion:" (gray text)
- **Line 2**: "Move: 9 -> 4" (green text jika ON, gray jika OFF)
- **Line 3**: "Confidence: Risky (Score: -1)" (light gray text)

## Future Improvements

1. **Alpha-Beta Pruning**: Replace Minimax dengan Alpha-Beta untuk performa lebih cepat
2. **Visual Indicators**: Highlight piece yang direkomendasikan di board
3. **Multiple Options**: Tampilkan top 3 moves dengan score masing-masing
4. **Statistics**: Track berapa kali player mengikuti rekomendasi
5. **Difficulty Levels**: 
   - Beginner: Selalu tampilkan
   - Intermediate: Tampilkan hanya jika diminta
   - Expert: Hanya tampilkan score tanpa move

## Notes

- Assistant menggunakan algoritma yang sama dengan AI opponent
- Score dihitung dari perspektif player
- Confidence berdasarkan minimax evaluation value
- Toggle status persisten selama game session
