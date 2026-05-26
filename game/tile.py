# tile.py — Tile với đồ họa nâng cấp

import pygame
import random
from settings import (
    TILE_SIZE, TILE_COLOR, TILE_WALKABLE,
    TILE_GRASS, TILE_LAND, TILE_WATER, TILE_WALL,
    TILE_GATE, TILE_END, TILE_TREE, TILE_ROCK,
    TILE_SAND, TILE_SNOW, TILE_LAVA, TILE_BRIDGE, TILE_CHEST,
)


class Tile:
    _detail_cache = {}   # lưu vị trí detail ngẫu nhiên theo (tile_type, col, row)

    def __init__(self, tile_type, col, row):
        self.tile_type = tile_type
        self.col       = col
        self.row       = row
        self.walkable  = TILE_WALKABLE.get(tile_type, False)
        self.color     = TILE_COLOR.get(tile_type, (0, 0, 0))
        # seed random dựa vào vị trí để mỗi tile có chi tiết cố định
        rng = random.Random(col * 997 + row * 31 + tile_type * 7)
        self._rng_val  = rng.random()
        self._rng_val2 = rng.random()
        self._anim_offset = rng.randint(0, 60)

    def draw(self, surface, offset_x=0, offset_y=0, tick=0):
        x = self.col * TILE_SIZE + offset_x
        y = self.row * TILE_SIZE + offset_y
        rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

        t = self.tile_type
        ts = TILE_SIZE

        if t == TILE_GRASS:
            self._draw_grass(surface, x, y, ts)
        elif t == TILE_LAND:
            self._draw_land(surface, x, y, ts)
        elif t == TILE_WATER:
            self._draw_water(surface, x, y, ts, tick)
        elif t == TILE_WALL:
            self._draw_wall(surface, x, y, ts)
        elif t == TILE_TREE:
            self._draw_tree(surface, x, y, ts)
        elif t == TILE_ROCK:
            self._draw_rock(surface, x, y, ts)
        elif t == TILE_SAND:
            self._draw_sand(surface, x, y, ts)
        elif t == TILE_SNOW:
            self._draw_snow(surface, x, y, ts)
        elif t == TILE_LAVA:
            self._draw_lava(surface, x, y, ts, tick)
        elif t == TILE_BRIDGE:
            self._draw_bridge(surface, x, y, ts)
        elif t == TILE_GATE:
            self._draw_gate(surface, x, y, ts, tick)
        elif t == TILE_END:
            self._draw_end(surface, x, y, ts, tick)
        elif t == TILE_CHEST:
            self._draw_chest(surface, x, y, ts)
        else:
            pygame.draw.rect(surface, self.color, rect)

        # Đường viền nhẹ
        pygame.draw.rect(surface, (0, 0, 0, 30), rect, 1)

    # ── Helpers ──────────────────────────────────────────────────────────

    def _draw_grass(self, s, x, y, ts):
        base = (44, 120, 44)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        # Biến tông nhẹ
        v = int(self._rng_val * 20) - 10
        tone = (max(0,min(255,base[0]+v)), max(0,min(255,base[1]+v)), max(0,min(255,base[2]+v)))
        pygame.draw.rect(s, tone, (x+2, y+2, ts-4, ts-4))
        # Cỏ nhỏ
        if self._rng_val > 0.6:
            gx = x + int(self._rng_val * (ts-6)) + 2
            gy = y + int(self._rng_val2 * (ts-8)) + 4
            pygame.draw.line(s, (30, 100, 30), (gx, gy+4), (gx-2, gy), 1)
            pygame.draw.line(s, (30, 100, 30), (gx, gy+4), (gx+2, gy), 1)

    def _draw_land(self, s, x, y, ts):
        base = (195, 165, 120)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        # Path texture
        v = int(self._rng_val * 15)
        pygame.draw.rect(s, (min(255,base[0]+v), min(255,base[1]+v-5), base[2]+v-10),
                         (x+1, y+1, ts-2, ts-2))

    def _draw_water(self, s, x, y, ts, tick):
        base = (25, 90, 185)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        # Sóng động
        wave = (tick // 8 + self._anim_offset) % 16
        for i in range(3):
            wx = x + int(self._rng_val * ts)
            wy = y + 8 + i * 10 + (wave % 4)
            pygame.draw.arc(s, (60, 140, 220),
                            pygame.Rect(wx - 6, wy - 3, 12, 6), 0, 3.14, 1)

    def _draw_wall(self, s, x, y, ts):
        pygame.draw.rect(s, (60, 60, 70), (x, y, ts, ts))
        # Gạch
        for ry in range(0, ts, 10):
            off = 10 if (ry // 10) % 2 else 0
            for rx in range(-off, ts, 20):
                pygame.draw.rect(s, (80, 75, 85),
                                 (x+rx+1, y+ry+1, 18, 8))
        pygame.draw.rect(s, (40, 40, 50), (x, y, ts, ts), 2)

    def _draw_tree(self, s, x, y, ts):
        # Đất nền
        pygame.draw.rect(s, (44, 100, 44), (x, y, ts, ts))
        # Thân cây
        tx, ty = x + ts//2, y + ts - 6
        pygame.draw.rect(s, (100, 65, 25), (tx-3, ty-8, 6, 10))
        # Tán lá
        r = ts // 2 - 3
        pygame.draw.circle(s, (20, 90, 20),  (tx, ty - r//2 - 4), r)
        pygame.draw.circle(s, (30, 120, 30), (tx, ty - r//2 - 6), r-3)

    def _draw_rock(self, s, x, y, ts):
        pygame.draw.rect(s, (80, 80, 85), (x, y, ts, ts))
        cx, cy = x + ts//2, y + ts//2
        r = ts // 2 - 5
        pygame.draw.ellipse(s, (105, 100, 100), (cx-r, cy-r//2-2, r*2, r+4))
        pygame.draw.ellipse(s, (130, 125, 120), (cx-r+2, cy-r//2-4, r*2-4, r))
        pygame.draw.ellipse(s, (90, 88, 85),  (cx-r, cy-r//2-2, r*2, r+4), 2)

    def _draw_sand(self, s, x, y, ts):
        base = (215, 190, 120)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        v = int(self._rng_val * 12)
        pygame.draw.rect(s, (min(255,base[0]+v), min(255,base[1]+v-3), base[2]), (x+2, y+2, ts-4, ts-4))
        # Gợn cát
        if self._rng_val > 0.5:
            sx = x + int(self._rng_val * (ts-10)) + 4
            sy = y + int(self._rng_val2 * (ts-8)) + 3
            pygame.draw.arc(s, (185, 160, 90), (sx, sy, 12, 5), 0, 3.14, 1)

    def _draw_snow(self, s, x, y, ts):
        base = (225, 235, 250)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        # Bông tuyết nhỏ
        if self._rng_val > 0.55:
            fx = x + int(self._rng_val * (ts-8)) + 3
            fy = y + int(self._rng_val2 * (ts-8)) + 3
            pygame.draw.circle(s, (200, 220, 255), (fx, fy), 2)

    def _draw_lava(self, s, x, y, ts, tick):
        base = (180, 45, 0)
        pygame.draw.rect(s, base, (x, y, ts, ts))
        # Lava bubbling
        phase = (tick // 5 + self._anim_offset) % 20
        if phase < 10:
            bx = x + int(self._rng_val * (ts - 10)) + 4
            by = y + int(self._rng_val2 * (ts - 10)) + 4
            r = max(1, phase // 3)
            pygame.draw.circle(s, (255, 120, 0), (bx, by), r)
        # Sáng viền
        pygame.draw.rect(s, (240, 80, 0), (x, y, ts, ts), 2)

    def _draw_bridge(self, s, x, y, ts):
        # Nước bên dưới
        pygame.draw.rect(s, (25, 90, 185), (x, y, ts, ts))
        # Ván cầu
        pygame.draw.rect(s, (150, 110, 55), (x+2, y+ts//2-5, ts-4, 10))
        # Đinh/thanh ngang
        for bx in range(x+4, x+ts-4, 8):
            pygame.draw.line(s, (120, 85, 35), (bx, y+ts//2-5), (bx, y+ts//2+5), 1)

    def _draw_gate(self, s, x, y, ts, tick):
        pygame.draw.rect(s, (60, 0, 80), (x, y, ts, ts))
        cx, cy = x + ts//2, y + ts//2
        phase = (tick + self._anim_offset) % 60
        r = ts // 2 - 4 + (phase % 6 > 3)
        pygame.draw.circle(s, (180, 0, 255), (cx, cy), r, 3)
        pygame.draw.circle(s, (220, 100, 255), (cx, cy), r//2)
        # Tia sáng
        import math
        for i in range(6):
            angle = math.radians(i * 60 + phase * 3)
            ex = cx + int(math.cos(angle) * (r+3))
            ey = cy + int(math.sin(angle) * (r+3))
            pygame.draw.line(s, (200, 80, 255), (cx, cy), (ex, ey), 1)

    def _draw_end(self, s, x, y, ts, tick):
        pygame.draw.rect(s, (80, 60, 0), (x, y, ts, ts))
        cx, cy = x + ts//2, y + ts//2
        phase = (tick + self._anim_offset) % 40
        r = ts // 2 - 4
        pygame.draw.circle(s, (255, 200, 0), (cx, cy), r)
        if phase < 20:
            pygame.draw.circle(s, (255, 240, 100), (cx, cy), r - 4)
        # Ngôi sao
        import math
        for i in range(5):
            angle = math.radians(i * 72 - 90)
            ex = cx + int(math.cos(angle) * (r-2))
            ey = cy + int(math.sin(angle) * (r-2))
            pygame.draw.line(s, (200, 150, 0), (cx, cy), (ex, ey), 2)

    def _draw_chest(self, s, x, y, ts):
        pygame.draw.rect(s, (80, 60, 20), (x, y, ts, ts))
        cx, cy = x + ts//2, y + ts//2
        # Hòm kho báu
        pygame.draw.rect(s, (150, 110, 30), (cx-10, cy-6, 20, 14))
        pygame.draw.rect(s, (180, 140, 50), (cx-10, cy-6, 20, 6))
        pygame.draw.rect(s, (220, 180, 60), (cx-10, cy-6, 20, 14), 2)
        # Khóa
        pygame.draw.circle(s, (255, 215, 0), (cx, cy+1), 3)

    def __repr__(self):
        return f"<Tile type={self.tile_type} ({self.col},{self.row})>"