__all__ = [
    "get_lowest_big", "get_highest_bit",
    "turn_on_bit", "turn_off_bit",
    "iterbits",
    "get_random_valid_bit", "get_random_bit"
]

import random

def get_lowest_bit(x):
    """
    Returns the index of the lowest/rightmost bit that's set to `1`.::

        get_lowest_bit(0b101010)
        >>> 0b10

    :arg: x: int
    """
    return (x & -x).bit_length()

def get_highest_bit(x):
    """
    Just like :ref:`get_lowest_bit`, but with the highest/leftmost bit.

    :arg: x: int
    """
    return x.bit_length()

def turn_on_bit(x, k):
    """
    Returns `x` with the `k`th bit set to `1`.

    :arg: x, k: int
    """
    return x | (1 << k)

def turn_off_bit(x, k):
    """
    Returns `x` with the `k`th bit set to `0`.

    :arg: x, k: int
    """
    return x & ~(1 << k)

def iterbits(x):
    """
    Iterates over all valid bits of `x`.::

        for bit in iterbits(0b101010):
            print(bin(bit))
    
    will print `0b10`, `0b1000`, and `0b100000`.

    If you need the index (1-based) of the bit rather than its value, you can use `bit.bit_length()`.

    :arg: x: int
    """
    while x:
        yield (x & -x)
        x &= x - 1

def get_random_valid_bit(x, rng=random, weights=None):
    """
    Returns the index (1-based index) of a random bit in `x` that's set to `1`.:: 

        get_random_valid_bit(0b101010)
    
    has a 1/3 chance of returning either `2`, `4`, or `6`.

    :arg: x: int
    :arg: rng: random.Random
    :arg: weights: None | list[float] = None
    """

    bits = tuple(iterbits(x))

    if weights is not None:
        weights = [weights[bit.bit_length() - 1] for bit in bits]

    # grrr why cant random.choice be weighted
    return rng.choices(bits, k=1, weights=weights)[0].bit_length()
        
def get_random_bit(x, rng=random, weights=None):
    """
    Returns the index (1-based index) of a random bit in `x`, whethet it's set to `1` or `0`. 
    
    :arg: x: int
    :arg: weights: None | list[float] = None
    """
    return rng.choices(range(x.bit_length()), k=1, weights=weights)[0]

class Iota(object):
    """
    A callable object that returns a number, incrementing it after each call. 
    """

    def __init__(self):
        self.reset()
    
    def reset(self):
        """
        Resets the value of this iota.
        """
        self.__value = 0
    
    def __call__(self):
        rv = self.__value
        self.__value += 1
        return rv