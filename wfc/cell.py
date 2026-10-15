from . import _utils

class Cell(object):
    def __init__(self, position, possibilities):
        self.position = position

        self._possibilities_mask = (1 << len(possibilities)) - 1
        self._collapsed_possibility = None
    
    @property
    def possibilities_mask(self):
        return self._possibilities_mask

    @property
    def entropy(self):
        return self._possibilities_mask.bit_count()
    
    def constrain(self, wfc, neighbor_possibilities_mask, neighbor_direction):
        mask = self._possibilities_mask

        for bit in _utils.iterbits(mask):
            possibility_index = bit.bit_length() - 1

            if not (wfc.valid_neighbor_masks[possibility_index][neighbor_direction.value] & neighbor_possibilities_mask):
                mask &= ~(1 << possibility_index)
        
        if mask == 0:
            raise Exception(f"Contradiction at {self.position}")
        
        constrained = mask != self._possibilities_mask
        self._possibilities_mask = mask
        return constrained

    def collapse(self, rng, weights):
        index = _utils.get_random_valid_bit(self._possibilities_mask, rng, weights) - 1
        self.collapse_to(index)
    
    def collapse_to(self, index):
        bit = 1 << index

        if not (self._possibilities_mask & bit):
            raise Exception(f"Collapsing {self.position} to an invalid possibility ({bin(bit)})")
        
        self._possibilities_mask = 1 << index
        self._collapsed_possibility = index

    @property
    def collapsed(self):
        return self._collapsed_possibility is not None
    
    def get_possibility(self, possibilities):
        if not self.collapsed:
            return None
        
        return possibilities[self._collapsed_possibility]

    def __str__(self):
        return "Cell(%s, %s)" % self.position