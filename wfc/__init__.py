from .cell import Cell
from .grid import Grid, GridSize
from .possibility import Possibility, Direction, Edge
from .wfc import WaveFunctionCollapse

__all__ = [
    "Cell",
    "Grid", "GridSize",
    "Possibility", "Direction", "Edge",
    "WaveFunctionCollapse",
    "resource_path"
]

from pathlib import Path
import sys

def resource_path(*parts):
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return base_path.joinpath(*parts)