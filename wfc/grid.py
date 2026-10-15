from .cell import Cell

import random

class GridSize(object):
    def __init__(self, x, y, cols, rows):
        self.x = x
        self.y = y
        self.cols = cols
        self.rows = rows

        self._cached_positions = None
    
    def get_positions(self):
        if self._cached_positions is None:
            x = self.x
            y = self.y
            self._cached_positions = tuple((x + col, y + row) for row in range(self.rows) for col in range(self.cols))

        return self._cached_positions

class Grid(object):
    def __init__(self, possibilities, rng=None):
        self.possibilities = possibilities
        self._non_collapsed_cells = { }
        self._collapsed_cells = { }

        self._rng = None

    @property
    def rng(self):
        return self._rng or random
    
    @property
    def all_cells(self):
        return self._non_collapsed_cells | self._collapsed_cells

    def get_cell_or_none(self, position):
        return self._non_collapsed_cells.get(position, None) or self._collapsed_cells.get(position, None)
    
    def get_or_create_cell(self, position):
        if (cell := self.get_cell_or_none(position)) is None:
            cell = self._non_collapsed_cells[position] = Cell(position, self.possibilities)

        return cell

    def get_cell_with_lowest_entropy(self, grid_size):
        candidates = list(filter(None, map(self._non_collapsed_cells.get, grid_size.get_positions())))

        if not candidates:
            return None

        lowest_entropy = min(candidates, key=Cell.entropy.fget).entropy
        return self.rng.choice([cell for cell in candidates if cell.entropy == lowest_entropy])

    def get_empty_positions(self, grid_size):
        return (position for position in grid_size.get_positions() if position not in self._non_collapsed_cells and position not in self._collapsed_cells)

    def collapse_cell(self, grid_size, weights=None):
        lowest_entropy_cell = self.get_cell_with_lowest_entropy(grid_size)

        if lowest_entropy_cell is None:
            empty_positions = list(self.get_empty_positions(grid_size))

            # all possible cells have already been collapsed
            if not empty_positions:
                return None

            lowest_entropy_cell = self.get_or_create_cell(self.rng.choice(empty_positions))

        lowest_entropy_cell.collapse(self.rng, weights)
        self._mark_cell_as_collapsed(lowest_entropy_cell)
        return lowest_entropy_cell

    def _mark_cell_as_collapsed(self, cell):
        self._collapsed_cells[cell.position] = cell
        del self._non_collapsed_cells[cell.position]

    def clear(self):
        self._non_collapsed_cells.clear()
        self._collapsed_cells.clear()