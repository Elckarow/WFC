#region modules and initialisation
from wfc import *
import os, pygame

pygame.init()
clock = pygame.time.Clock()

TILESIZE_IN_SPRITESHEET = 16
TILESIZE_IN_WINDOW = 32

COLOR_000 = (0, 0, 0)
COLOR_6D6D6D = (109, 109, 109)
COLOR_FDFDFD = (248, 248, 248)

grid_size = GridSize(0, 0, 40, 20)

main_surface = pygame.display.set_mode((grid_size.cols * TILESIZE_IN_WINDOW, grid_size.rows * TILESIZE_IN_WINDOW))
pygame.display.set_caption("Wave Function Collapse")

SPRITESHEET_PATH = resource_path("wfc", "tileset.png")
spritesheet = pygame.image.load(SPRITESHEET_PATH).convert_alpha()
#endregion

#region possibilities
class TestPossibility(Possibility):
    def __init__(self, edges, name, surface):
        super().__init__(edges, name)
        self.surface = surface

grass  = TestPossibility((Edge.Grass,  Edge.Grass,  Edge.Grass,  Edge.Grass),  "grass",  spritesheet.subsurface(pygame.Rect(16, 0, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
water  = TestPossibility((Edge.Water,  Edge.Water,  Edge.Water,  Edge.Water),  "water",  spritesheet.subsurface(pygame.Rect(128, 176, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest = TestPossibility((Edge.Forest, Edge.Forest, Edge.Forest, Edge.Forest), "forest", spritesheet.subsurface(pygame.Rect(16,  128, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

coast_n  = TestPossibility((Edge.Grass, Edge.Water, Edge.Coast_N, Edge.Coast_N), "coast_n", spritesheet.subsurface(pygame.Rect(128, 160, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_s  = TestPossibility((Edge.Water, Edge.Grass, Edge.Coast_S, Edge.Coast_S), "coast_s", spritesheet.subsurface(pygame.Rect(128, 192, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_w  = TestPossibility((Edge.Coast_W, Edge.Coast_W, Edge.Grass, Edge.Water), "coast_w", spritesheet.subsurface(pygame.Rect(112, 176, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_e  = TestPossibility((Edge.Coast_E, Edge.Coast_E, Edge.Water, Edge.Grass), "coast_e", spritesheet.subsurface(pygame.Rect(144, 176, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

coast_nw = TestPossibility((Edge.Grass, Edge.Coast_W, Edge.Grass, Edge.Coast_N), "coast_nw", spritesheet.subsurface(pygame.Rect(112, 160, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_sw = TestPossibility((Edge.Coast_W, Edge.Grass, Edge.Grass, Edge.Coast_S), "coast_sw", spritesheet.subsurface(pygame.Rect(112, 192, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_ne = TestPossibility((Edge.Grass, Edge.Coast_E, Edge.Coast_N, Edge.Grass), "coast_ne", spritesheet.subsurface(pygame.Rect(144, 160, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
coast_se = TestPossibility((Edge.Coast_E, Edge.Grass, Edge.Coast_S, Edge.Grass), "coast_se", spritesheet.subsurface(pygame.Rect(144, 192, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

forest_n  = TestPossibility((Edge.Grass, Edge.Forest, Edge.Forest_N, Edge.Forest_N), "forest_n", spritesheet.subsurface(pygame.Rect(16, 112, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_s  = TestPossibility((Edge.Forest, Edge.Grass, Edge.Forest_S, Edge.Forest_S), "forest_s", spritesheet.subsurface(pygame.Rect(16, 114, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_w  = TestPossibility((Edge.Forest_W, Edge.Forest_W, Edge.Grass, Edge.Forest), "forest_w", spritesheet.subsurface(pygame.Rect(0,  128, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_e  = TestPossibility((Edge.Forest_E, Edge.Forest_E, Edge.Forest, Edge.Grass), "forest_e", spritesheet.subsurface(pygame.Rect(32, 128, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

forest_nw = TestPossibility((Edge.Grass, Edge.Forest_W, Edge.Grass, Edge.Forest_N), "forest_nw", spritesheet.subsurface(pygame.Rect(0,  112, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_sw = TestPossibility((Edge.Forest_W, Edge.Grass, Edge.Grass, Edge.Forest_S), "forest_sw", spritesheet.subsurface(pygame.Rect(0,  144, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_ne = TestPossibility((Edge.Grass, Edge.Forest_E, Edge.Forest_N, Edge.Grass), "forest_ne", spritesheet.subsurface(pygame.Rect(32, 112, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
forest_se = TestPossibility((Edge.Forest_E, Edge.Grass, Edge.Forest_S, Edge.Grass), "forest_se", spritesheet.subsurface(pygame.Rect(32, 144, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

rocks_n  = TestPossibility((Edge.Grass, Edge.Rocks, Edge.Rocks_N, Edge.Rocks_N), "rocks_n", spritesheet.subsurface(pygame.Rect(16, 64, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_s  = TestPossibility((Edge.Rocks, Edge.Grass, Edge.Rocks_S, Edge.Rocks_S), "rocks_s", spritesheet.subsurface(pygame.Rect(16, 96, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_w  = TestPossibility((Edge.Rocks_W, Edge.Rocks_W, Edge.Grass, Edge.Rocks), "rocks_w", spritesheet.subsurface(pygame.Rect(0,  80, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_e  = TestPossibility((Edge.Rocks_E, Edge.Rocks_E, Edge.Rocks, Edge.Grass), "rocks_e", spritesheet.subsurface(pygame.Rect(32, 80, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

rocks_nw = TestPossibility((Edge.Grass, Edge.Rocks_W, Edge.Grass, Edge.Rocks_N), "rocks_nw", spritesheet.subsurface(pygame.Rect(0,  64, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_sw = TestPossibility((Edge.Rocks_W, Edge.Grass, Edge.Grass, Edge.Rocks_S), "rocks_sw", spritesheet.subsurface(pygame.Rect(0,  96, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_ne = TestPossibility((Edge.Grass, Edge.Rocks_E, Edge.Rocks_N, Edge.Grass), "rocks_ne", spritesheet.subsurface(pygame.Rect(32, 64, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))
rocks_se = TestPossibility((Edge.Rocks_E, Edge.Grass, Edge.Rocks_S, Edge.Grass), "rocks_se", spritesheet.subsurface(pygame.Rect(32, 96, TILESIZE_IN_SPRITESHEET, TILESIZE_IN_SPRITESHEET)))

no_cell_solid = pygame.Surface((TILESIZE_IN_WINDOW, TILESIZE_IN_WINDOW))
no_cell_solid.fill(COLOR_000)

entropy_solid = pygame.Surface((TILESIZE_IN_WINDOW, TILESIZE_IN_WINDOW))
entropy_solid.fill(COLOR_6D6D6D)
entropy_font = pygame.font.Font(pygame.font.get_default_font(), int(TILESIZE_IN_WINDOW * 0.75))
#endregion

possibilities = [
    grass, water, forest,
    coast_n, coast_s, coast_w, coast_e,
    coast_nw, coast_sw, coast_ne, coast_se,
    forest_n, forest_s, forest_w, forest_e,
    forest_nw, forest_sw, forest_ne, forest_se,
    rocks_n, rocks_s, rocks_w, rocks_e,
    rocks_nw, rocks_sw, rocks_ne, rocks_se,
]


# for the LIFE OF ME i cannot manage to create anything pretty
weights = [
    70, 5, 8,
    4, 4, 4, 4,
    1, 1, 1, 1,
    5, 5, 5, 5,
    1, 1, 1, 1,
    2, 2, 2, 2,
    1, 1, 1, 1,
]

grid = Grid(possibilities)
grid_size = GridSize(0, 0, 40, 20)
    
wfc = WaveFunctionCollapse(possibilities, weights)

def main():
    auto = False
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # left
                    auto = False
                    wfc.update(grid, grid_size)

                elif event.button == 2: # middle
                    grid.clear()

                elif event.button == 3: # right
                    auto = True
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 3:
                    auto = False

        if auto:
            wfc.update(grid, grid_size)

        main_surface.fill(COLOR_FDFDFD)

        for position in grid_size.get_positions():
            cell = grid.get_cell_or_none(position)
            
            x = position[0] * TILESIZE_IN_WINDOW
            y = position[1] * TILESIZE_IN_WINDOW

            surface_to_blit: pygame.Surface

            if cell is None:
                surface_to_blit = no_cell_solid

            elif cell.collapsed:
                possibility_surface = cell.get_possibility(possibilities).surface
                surface_to_blit = pygame.transform.scale(possibility_surface, (TILESIZE_IN_WINDOW, TILESIZE_IN_WINDOW))

            else:
                entropy_container = pygame.Surface((TILESIZE_IN_WINDOW, TILESIZE_IN_WINDOW))
                entropy_container.blit(entropy_solid, (0, 0))

                entroy_text = entropy_font.render(str(cell.entropy), True, COLOR_000)
                entropy_container.blit(entroy_text, (0, 0))

                surface_to_blit = entropy_container

            main_surface.blit(surface_to_blit, (x, y))

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
    pygame.quit()