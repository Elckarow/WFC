from .possibility import Direction

class WaveFunctionCollapse(object):
    def __init__(self, possibilities, weights=None):
        assert (weights is None or len(weights) == len(possibilities))
        self.weights = weights
        
        self.possibilities = possibilities
        self.valid_neighbor_masks = [ ]

        for possibility in possibilities:
            direction_masks = [ ]

            for direction in Direction:
                mask = 0
                edge = possibility.edges[direction.value]
                opposite_edge_index = direction.opposite.value

                for i, possible_neighbor in enumerate(possibilities):
                    if edge == possible_neighbor.edges[opposite_edge_index]:
                        mask |= 1 << i
            
                direction_masks.append(mask)
            
            self.valid_neighbor_masks.append(direction_masks)
    
    def update(self, grid, grid_size):
        if (lowest_entropy_cell := grid.collapse_cell(grid_size, self.weights)) is None:
            return False

        self._propagate(lowest_entropy_cell, grid, grid_size)
        return True

    def get_neighbor_position(self, current_cell, direction, grid_size):
        x, y = current_cell.position

        match (direction):
            case Direction.North:
                y -= 1
            case Direction.South:
                y += 1
            case Direction.West:
                x -= 1
            case Direction.East:
                x += 1
        
        neighbor_out_of_bounds = (
            (x < grid_size.x) or ((grid_size.x + grid_size.cols) <= x) or
            (y < grid_size.y) or ((grid_size.y + grid_size.rows) <= y)
        )
        return None if neighbor_out_of_bounds else (x, y)

    def _propagate(self, propagate_from, grid, grid_size):
        propagation_stack = [ propagate_from ]

        # speed up some names look up
        pop_stack = propagation_stack.pop
        push_stack = propagation_stack.append
        get_neighbor_position = self.get_neighbor_position
        get_or_create_cell = grid.get_or_create_cell

        directions = tuple(Direction)
        
        while (propagation_stack):
            current_cell = pop_stack()

            current_cell_possibilities_mask = current_cell.possibilities_mask

            for direction in directions:
                neighbor_position = get_neighbor_position(current_cell, direction, grid_size)

                if neighbor_position is None:
                    continue

                neighbor_cell = get_or_create_cell(neighbor_position)

                if neighbor_cell.collapsed:
                    continue

                direction_to_current_cell = direction.opposite
                constrained = neighbor_cell.constrain(self, current_cell_possibilities_mask, direction_to_current_cell)

                if constrained:
                    push_stack(neighbor_cell)