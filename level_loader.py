from settings import COLS, ROWS
from player import Player
from guard import Guard
from game_objects import Wall

def load_level_file(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f if line.strip()]
    if len(lines) != ROWS or any(len(r) != COLS for r in lines):
        raise ValueError(f"Level {path} must be {COLS}x{ROWS}.")
    return lines

def find_corridor_waypoints(level_map, gx, gy, tile):
    h = len(level_map)
    w = len(level_map[0])

    left = gx
    while left-1 >= 0 and level_map[gy][left-1] != "#":
        left -= 1
    right = gx
    while right+1 < w and level_map[gy][right+1] != "#":
        right += 1
    if right-left >= 3:
        p1 = (left*tile + tile//2, gy*tile + tile//2)
        p2 = (right*tile + tile//2, gy*tile + tile//2)
        return [p1, p2]

    up = gy
    while up-1 >= 0 and level_map[up-1][gx] != "#":
        up -= 1
    down = gy
    while down+1 < h and level_map[down+1][gx] != "#":
        down += 1
    p1 = (gx*tile + tile//2, up*tile + tile//2)
    p2 = (gx*tile + tile//2, down*tile + tile//2)
    return [p1, p2]

def build_level(level_map, level_i, tile, assets, sound):
    walls, guards = [], []
    player = None
    key_rect = None
    exit_rect = None
    difficulty = 1.0 + level_i * 0.12

    for ry, row in enumerate(level_map):
        for cx, ch in enumerate(row):
            x, y = cx*tile, ry*tile
            if ch == "#":
                walls.append(Wall((x, y), assets.wall))
            elif ch == "P":
                player = Player((x + tile//6, y + tile//6), assets.player, sound)
            elif ch == "G":
                wps = find_corridor_waypoints(level_map, cx, ry, tile)
                guards.append(Guard((x + tile//6, y + tile//6), assets.guard, wps, tile, difficulty))
            elif ch == "K":
                s = assets.key.get_width()
                key_rect = (x+tile//2-s//2, y+tile//2-s//2, s, s)
            elif ch == "E":
                s = assets.door.get_width()
                exit_rect = (x+tile//2-s//2, y+tile//2-s//2, s, s)

    return player, walls, guards, key_rect, exit_rect
