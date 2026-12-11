# Maze-Graph

A random maze generator written in Python. It treats the maze as a graph on a grid of cells, carves the corridors with random walks, then draws the maze with `turtle` and animates the solution path in blue.

Every run gives a new maze. Each one is a *perfect maze*: every cell can be reached, and there is exactly one route between any two cells.

## How it works

1. **Grid**: The 1500 × 720 drawing area is split into `rows × columns` cells. The requested size is snapped to the nearest value that divides the area evenly, so every cell has a whole-number width and height. When two values are equally close, one is picked at random.
2. **Main path**: A random walk starts at the top-left cell and moves up, down, left or right, never revisiting a cell. If it gets stuck, it restarts. Once it reaches the bottom-right cell, that walk is the solution.
3. **Branches**: The program picks a random cell that isn't part of the maze yet and walks randomly from it until it joins a corridor that already exists. This repeats until every cell is connected, which creates the dead ends and side passages.
4. **Walls**: Every step of every walk removes the wall between the two cells it connects. Openings are also cut on the left side of the top-left cell (entrance) and the right side of the bottom-right cell (exit).
5. **Drawing**: The remaining walls are drawn in black, and then the solution path is traced in blue.

## Requirements

- Python 3
- `turtle`, which is part of the standard library. On some Linux systems you need to install Tkinter separately, for example `sudo apt install python3-tk`.

There are no third-party packages to install.

## Usage

```bash
git clone https://github.com/civatasomon/Maze-Graph.git
cd Maze-Graph
python maths_apply.py
```

A window opens with the maze, and the solution path is drawn into it. Close the window to exit.

### Changing the maze size

Edit this line in `maths_apply.py`:

```python
grid = only_maths.grid(25, 32)   # (rows, columns)
```

Values are rounded to the nearest supported size:

| | Supported values |
|---|---|
| Rows | 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 32, 36, 40, 45, 48 |
| Columns | 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 32, 40, 48, 50 |

For example, the default `(25, 32)` produces a 24 × 32 maze.

## Project structure

```
Maze-Graph/
├── only_maths.py    # maze logic: grid, random-walk paths, walls to remove
└── maths_apply.py   # drawing with turtle; run this file
```

### Functions in `only_maths.py`

| Function | Purpose |
|---|---|
| `grid(row, column)` | Builds the grid's corner coordinates after snapping the size to a supported value |
| `middle_points(grid)` | Returns the center point of each cell. These are the graph's nodes. |
| `path(middles)` | Random walk from the top-left to the bottom-right cell (the solution) |
| `other_paths(middles, path)` | Random walks that connect every remaining cell to the maze |
| `pierced_edges(path, middles, grid, other_paths)` | Lists the wall segments to remove, plus the entrance and exit |
| `transposed(layout)` | Swaps rows and columns, used to draw the vertical walls |
| `cango(direction, all_pos)` | Checks whether a move stays inside the maze and avoids visited cells |

## Notes

- The drawing area is 1500 × 720 pixels, so on a smaller screen the maze may be cut off at the edges.
- Large mazes (for example 48 × 50) can take a while to generate, because the walks restart whenever they get stuck.
