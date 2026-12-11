# Maze-Graph

A random maze generator written in Python. It treats the maze as a graph on a grid of cells, carves the corridors with random walks, then draws the maze with `turtle` and animates the solution path in blue.

Every run gives a new maze. Each one is a *perfect maze*: every cell can be reached, and there is exactly one route between any two cells.

![Example maze](images/50x50_example.png)

## How it works

1. **Grid**: The 1500 × 720 drawing area is split into `rows × columns` cells. The requested size is snapped to the nearest supported value, chosen so that every cell's width and height (such as 46.875 or 22.5) can be stored exactly as a floating-point number. That keeps the coordinate comparisons exact. When two values are equally close, one is picked at random.
2. **Main path**: A random walk starts at the top-left cell and moves up, down, left or right, never revisiting a cell. When it reaches a dead end, it steps back one cell and tries another direction, until it reaches the bottom-right cell. That walk is the solution.
3. **Branches**: The program picks a random cell that isn't part of the maze yet and walks randomly from it until it joins a corridor that already exists. This repeats until every cell is connected, which creates the dead ends and side passages.
4. **Walls**: Every step of every walk removes the wall between the two cells it connects. Openings are also cut on the left side of the top-left cell (entrance) and the right side of the bottom-right cell (exit).
5. **Drawing**: The walls are drawn in black, with the pen lifted over every removed wall. Then the solution path is traced in blue.

Generation is fast even at the largest size: a 48 × 50 maze takes well under a second. Most of the run time is the animation.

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
grid = only_maths.grid(50, 50)   # (rows, columns)
```

Values are rounded to the nearest supported size:

| | Supported values |
|---|---|
| Rows | 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 32, 36, 40, 45, 48 |
| Columns | 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 32, 40, 48, 50 |

For example, the default `(50, 50)` produces a 48 × 50 maze.

The size of the drawing area is set by `WIDTH, HEIGHT = 1500, 720` at the top of `only_maths.py`.

## Project structure

```
Maze-Graph/
├── only_maths.py    # maze logic: grid, random-walk paths, walls to remove
├── maths_apply.py   # drawing with turtle; run this file
└── images/          # example screenshots
```

### Functions in `only_maths.py`

| Function | Purpose |
|---|---|
| `grid(row, column)` | Builds the grid's corner coordinates after snapping the size to a supported value |
| `middle_points(grid)` | Returns the center point of each cell. These are the graph's nodes. |
| `path(middles)` | Random walk with backtracking from the top-left to the bottom-right cell (the solution) |
| `other_paths(middles, path)` | Random walks that connect every remaining cell to the maze |
| `pierced_edges(path, middles, grid, other_paths)` | Collects the set of walls to remove, plus the entrance and exit |
| `edge_deleter(edge_deletes, path, dx, dy)` | Adds the walls that one path passes through to the set |
| `transposed(layout)` | Swaps rows and columns, used to draw the vertical walls |
| `cango(direction, all_pos)` | Checks whether a move stays inside the maze and avoids visited cells |

## Notes

- The window is set to 1560 × 790 pixels, so on a smaller screen the maze may be cut off at the edges.