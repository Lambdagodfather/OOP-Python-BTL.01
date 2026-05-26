# map.py — Lớp Map

import pygame
import random
from tile import Tile
from monster import create_monster
from settings import (
    MAP_ROWS, MAP_COLS, MAP_DATA, MONSTER_SPAWN,
    TILE_GATE, TILE_END, TILE_CHEST, MAP_DROPS,
)


class Map:
    def __init__(self, map_index):
        self.index    = map_index
        self.tiles    = self._build_tiles(map_index)
        self.monsters = self._spawn_monsters(map_index)
        self._tick    = 0

    @staticmethod
    def _build_tiles(map_index):
        data = MAP_DATA[map_index]
        return [
            [Tile(data[row][col], col, row) for col in range(MAP_COLS)]
            for row in range(MAP_ROWS)
        ]

    @staticmethod
    def _spawn_monsters(map_index):
        return [create_monster(kind, col, row) for col, row, kind in MONSTER_SPAWN[map_index]]

    def tile_at(self, col, row):
        if 0 <= row < MAP_ROWS and 0 <= col < MAP_COLS:
            return self.tiles[row][col]
        return None

    def is_walkable(self, col, row):
        tile = self.tile_at(col, row)
        return tile is not None and tile.walkable

    def entity_at(self, col, row):
        for m in self.monsters:
            if m.alive and m.col == col and m.row == row:
                return m
        return None

    def is_gate(self, col, row):
        tile = self.tile_at(col, row)
        return tile is not None and tile.tile_type == TILE_GATE

    def is_end(self, col, row):
        tile = self.tile_at(col, row)
        return tile is not None and tile.tile_type == TILE_END

    def alive_monsters(self):
        return [m for m in self.monsters if m.alive]

    def draw(self, surface, offset_x=0, offset_y=0):
        self._tick += 1
        for row in self.tiles:
            for tile in row:
                tile.draw(surface, offset_x, offset_y, self._tick)
        for monster in self.alive_monsters():
            monster.draw(surface, offset_x, offset_y)

    def update_monsters(self, game_state):
        for monster in self.alive_monsters():
            monster.act(game_state)

    def __repr__(self):
        return f"<Map index={self.index} monsters={len(self.monsters)}>"


def get_drop_for(monster, map_index: int) -> str | None:
    """Trả về item_id ngẫu nhiên hoặc None (50% rơi đồ)."""
    if map_index >= len(MAP_DROPS):
        return None
    table = MAP_DROPS[map_index]
    kind  = type(monster).__name__.lower()
    # Map class name → key
    name_map = {
        "goblin":    "goblin",
        "archer":    "archer",
        "werewolf":  "werewolf",
        "snowwolf":  "snowwolf",
        "firelemon": "firedem",
        "firedemon": "firedem",
        "boss":      "boss",
    }
    key = name_map.get(kind)
    if key is None:
        # Try matching by monster.name attribute
        for k in table:
            if k in monster.name.lower():
                key = k
                break
    drops = table.get(key, [])
    if not drops:
        return None
    # 60% cơ hội rơi đồ
    if random.random() < 0.6:
        return random.choice(drops)
    return None