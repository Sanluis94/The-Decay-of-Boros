from pathlib import Path
import re
import pygame
from csv import reader
from config import tile_size

def _frame_order(path):
    parts = re.split(r'(\d+)', path.as_posix().casefold())
    return [int(part) if index % 2 else part for index, part in enumerate(parts)]


def import_folder(path):
    frames = (frame for frame in Path(path).rglob('*')
              if frame.is_file() and frame.suffix.lower() in {'.png', '.jpg', '.jpeg', '.bmp', '.gif'})
    return [pygame.image.load(str(frame)).convert_alpha()
            for frame in sorted(frames, key=_frame_order)]


def import_csv_layout(path):
    terrain_map = []
    with open(path) as map:
        level = reader(map,delimiter = ",")
        for row in level:
            terrain_map.append(list(row))

        return terrain_map

def import_cut_graphic(path):
    surface = pygame.image.load(path).convert_alpha()
    tile_num_x = int(surface.get_size()[0] / tile_size)
    tile_num_y = int(surface.get_size()[1]// tile_size)

    cut_tiles = []
    for row in range(tile_num_y):
        for col in range(tile_num_x):
            x = col * tile_size
            y = row * tile_size
            new_surf = pygame.Surface((tile_size,tile_size))
            new_surf.blit(surface,(0,0),pygame.Rect(x,y,tile_size,tile_size))
            cut_tiles.append(new_surf)

    return cut_tiles

