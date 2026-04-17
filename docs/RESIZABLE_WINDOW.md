# Checkers Game - Resizable Window Feature

## Overview
Game window sekarang **fully resizable** dengan responsive layout yang menyesuaikan ukuran window.

## Features

### 1. **Resizable Window**
- Initial size: 900x600 pixels
- Minimum size: 700x500 pixels  
- Drag window corner/edge untuk resize
- Layout auto-adjust ke ukuran baru

### 2. **Responsive Layout**
- **Board area**: ~60% lebar window (kiri)
- **Info panel**: ~40% lebar window (kanan)
- **Auto-scaling fonts**: Font size adjust based on window height
- **Dynamic positioning**: Semua elements reposition saat resize

### 3. **Minimum Size Protection**
- Width minimum: 700px (untuk readability)
- Height minimum: 500px (untuk board + info panel)
- Window tidak bisa lebih kecil dari minimum

## Layout Calculation

```python
def get_scaled_layout(w, h):
    board_area_width = int(w * 0.60)      # 60% untuk board
    info_panel_x = board_area_width + 30   # Info panel offset
    
    # Font scaling
    base_font_size = max(18, min(25, int(h / 24)))
    small_font_size = max(12, min(18, int(h / 33)))
    
    # Responsive positions (as % of height)
    turn_y = int(h * 0.04)          # 4% dari atas
    ai_suggest_y = int(h * 0.12)    # 12% dari atas
    winner_y = int(h * 0.25)        # 25% dari atas
    pos_numbers_y = int(h * 0.32)   # 32% dari atas
    metrics_y = int(h * 0.40)       # 40% dari atas
```

## Window Sizes Examples

### Small Window (700x500)
```
┌───────────────┬─────────────────┐
│               │ Turn            │
│   BOARD       │ AI Suggest      │
│   448x448     │ Winner          │
│               │ Pos #           │
│               │ Metrics         │
└───────────────┴─────────────────┘
Font: 18pt/12pt
```

### Default Window (900x600)
```
┌─────────────────┬──────────────────────┐
│                 │ Turn                 │
│                 │                      │
│   BOARD         │ AI Suggestion        │
│   448x448       │ Confidence           │
│                 │                      │
│                 │ Winner               │
│                 │                      │
│                 │ Position Numbers     │
│                 │                      │
│                 │ Algorithm Stats:     │
│                 │ MINIMAX / ALPHA-BETA │
│                 │ IMPROVEMENT          │
└─────────────────┴──────────────────────┘
Font: 23pt/16pt
```

### Large Window (1200x800)
```
┌────────────────────┬─────────────────────────────┐
│                    │ Turn (larger font)          │
│                    │                             │
│                    │ AI Suggestion               │
│   BOARD            │ Move: 17 -> 13              │
│   448x448          │ Confidence: High (2)        │
│                    │                             │
│                    │ Winner                      │
│                    │                             │
│                    │ Position Numbers: ON        │
│                    │                             │
│                    │ Algorithm Stats:            │
│                    │                             │
│                    │ MINIMAX:                    │
│                    │   Nodes: 150                │
│                    │   Time: 2.3ms               │
│                    │                             │
│                    │ ALPHA-BETA:                 │
│                    │   Nodes: 85                 │
│                    │   Time: 1.1ms               │
│                    │   Pruned: 65                │
│                    │                             │
│                    │ IMPROVEMENT:                │
│                    │   -43.3% nodes              │
│                    │   +52.2% speed              │
└────────────────────┴─────────────────────────────┘
Font: 25pt/18pt (max size)
```

## Usage

### Resize Window
- **Drag corner**: Change both width and height
- **Drag edge**: Change width or height only
- **Double-click title bar**: Maximize (OS-dependent)

### Keyboard Controls
- **N**: Toggle Position Numbers
- **H**: Toggle Player Assistant

## Technical Implementation

### VIDEORESIZE Event Handler
```python
if event.type == VIDEORESIZE:
    # Enforce minimum size
    window_width = max(event.w, min_width)
    window_height = max(event.h, min_height)
    
    # Recreate display surface
    DISPLAYSURF = pg.display.set_mode((window_width, window_height), RESIZABLE)
    
    # Recalculate layout
    layout = get_scaled_layout(window_width, window_height)
    
    # Recreate fonts with new sizes
    main_font = pg.font.SysFont("Arial", layout['main_font_size'])
    small_font = pg.font.SysFont("Arial", layout['small_font_size'])
```

### Font Scaling Formula
- **Main font**: `max(18, min(25, height / 24))`
  - Minimum: 18pt (small windows)
  - Maximum: 25pt (large windows)
  - Scales with window height

- **Small font**: `max(12, min(18, height / 33))`
  - Minimum: 12pt (small windows)
  - Maximum: 18pt (large windows)
  - Scales with window height

### Position Calculation
All Y positions calculated as **percentage of window height**:
- Turn indicator: 4% from top
- AI Suggestion: 12% from top
- Winner message: 25% from top
- Position Numbers: 32% from top
- Metrics panel: 40% from top

## Current Limitations

### Board Size is Fixed
- Board image: 448x448 pixels (fixed)
- Board position: (26, 26) (fixed offset)
- Board does NOT scale with window size
- This is intentional untuk maintain piece clarity

### Why Board Doesn't Scale?
1. **Clarity**: Scaling board image causes blur/pixelation
2. **Click accuracy**: Scaled coordinates kompleks untuk mouse events
3. **Performance**: Real-time image scaling expensive
4. **Consistency**: Fixed board size = consistent gameplay experience

## Future Enhancements

### For True Board Scaling:
1. **Vector graphics**: Replace PNG dengan SVG board
2. **Coordinate transformation**: Scale mouse click positions
3. **Dynamic piece sizing**: Scale pieces with board
4. **Smooth scaling**: Use pygame.transform.smoothscale()

### Example Implementation (Future):
```python
scaled_board = pg.transform.smoothscale(BOARD, (new_width, new_height))
scaled_pieces = pg.transform.smoothscale(PIECE, (new_size, new_size))
# + coordinate transformation for mouse events
```

## Recommended Window Sizes

| Size | Width | Height | Use Case |
|------|-------|--------|----------|
| **Minimum** | 700 | 500 | Compact display |
| **Default** | 900 | 600 | Recommended |
| **Comfortable** | 1000 | 700 | Better info visibility |
| **Large** | 1200 | 800 | Presentations/demos |

## Notes

- Window size preference not saved (resets setiap session)
- Resize tidak affect gameplay atau AI performance
- Info panel automatically truncate jika window terlalu kecil
- Board tetap di posisi fixed (tidak center/scale)
