import enum
from ._utils import Iota

_iota = Iota()

class Direction(enum.IntEnum):
    _iota.reset()

    # `enum.auto()` makes things weird
    North = _iota()
    South = _iota()
    West  = _iota()
    East  = _iota()

    @property
    def opposite(self):
        match (self):
            case Direction.North:
                return Direction.South
            case Direction.South:
                return Direction.North
            case Direction.East:
                return Direction.West
            case Direction.West:
                return Direction.East
            case _:
                return None

class Edge(enum.IntEnum):
    _iota.reset()

    Grass  = _iota()
    Water  = _iota()
    Forest = _iota()

    Coast_N = _iota()
    Coast_S = _iota()
    Coast_W = _iota()
    Coast_E = _iota()

    Forest_N = _iota()
    Forest_S = _iota()
    Forest_W = _iota()
    Forest_E = _iota()

    Rocks_N = _iota()
    Rocks_S = _iota()
    Rocks_W = _iota()
    Rocks_E = _iota()

    Rocks = _iota()


class Possibility(object):
    # `edges` must be in the same order as the members of `Direction`
    def __init__(self, edges, name):
        edges = tuple(edges)
        assert len(edges) == len(Direction)
        self.edges = edges

        self.name = name

    def __str__(self):
        return "Possibility(%s)" % self.name