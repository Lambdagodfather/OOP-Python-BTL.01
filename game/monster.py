# monster.py — Các loại quái với đồ họa nâng cấp

from __future__ import annotations
import pygame
import math
from entity import Entity
from settings import (
    TILE_SIZE,
    GOBLIN_HP, GOBLIN_ATK, GOBLIN_DEF, GOBLIN_RANGE,
    ARCHER_HP, ARCHER_ATK, ARCHER_DEF, ARCHER_RANGE,
    BOSS_HP,   BOSS_ATK,   BOSS_DEF,   BOSS_RANGE,
    WEREWOLF_HP, WEREWOLF_ATK, WEREWOLF_DEF, WEREWOLF_RANGE,
    SNOWWOLF_HP, SNOWWOLF_ATK, SNOWWOLF_DEF, SNOWWOLF_RANGE,
    FIREDEM_HP,  FIREDEM_ATK,  FIREDEM_DEF,  FIREDEM_RANGE,
)


class Monster(Entity):
    attack_range = 1
    exp_reward   = 5
    score_reward = 10
    color_main   = (0, 160, 0)
    color_edge   = (0, 80, 0)
    label_char   = "?"

    def __init__(self, name, hp, mp, attack, defense, col, row):
        super().__init__(name, hp, mp, attack, defense, col, row)
        self._tick = 0

    def _pursue_and_attack(self, game_state):
        player = game_state.player
        if not player.alive:
            return
        dist = self.distance_to(player)
        if dist <= self.attack_range:
            dmg = self.do_attack(player)
            game_state.add_log(f"{self.name} tấn công Hero: -{dmg} HP")
        else:
            self._step_toward(player, game_state.current_map)

    def _step_toward(self, target, current_map):
        dx = 0 if target.col == self.col else (1 if target.col > self.col else -1)
        dy = 0 if target.row == self.row else (1 if target.row > self.row else -1)
        if abs(target.col - self.col) >= abs(target.row - self.row):
            options = [(dx, 0), (0, dy), (-dx, 0), (0, -dy)]
        else:
            options = [(0, dy), (dx, 0), (0, -dy), (-dx, 0)]
        for ddx, ddy in options:
            nc, nr = self.col + ddx, self.row + ddy
            if current_map.is_walkable(nc, nr) and not current_map.entity_at(nc, nr):
                self.move_to(nc, nr)
                return

    def act(self, game_state):
        self._tick += 1
        self._pursue_and_attack(game_state)

    def draw(self, surface, offset_x=0, offset_y=0):
        x  = self.col * TILE_SIZE + offset_x
        y  = self.row * TILE_SIZE + offset_y
        self._draw_body(surface, x, y)
        self._draw_hp_bar(surface, x, y)

    def _draw_body(self, surface, x, y):
        """Override trong subclass để vẽ sprite riêng."""
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2
        r  = TILE_SIZE // 2 - 5
        # Shadow
        pygame.draw.ellipse(surface, (0, 0, 0, 80),
                            (cx - r, cy + r - 3, r * 2, 6))
        pygame.draw.circle(surface, self.color_main, (cx, cy), r)
        pygame.draw.circle(surface, self.color_edge, (cx, cy), r, 2)
        font  = pygame.font.SysFont(None, 18)
        label = font.render(self.label_char, True, (255, 255, 255))
        surface.blit(label, (cx - label.get_width()//2, cy - label.get_height()//2))

    def _draw_hp_bar(self, surface, x, y):
        bar_w = TILE_SIZE - 4
        ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, (100, 0, 0), (x+2, y+2, bar_w, 4))
        green = max(0, int(255 * ratio))
        red   = max(0, int(255 * (1 - ratio)))
        pygame.draw.rect(surface, (red, green, 0), (x+2, y+2, int(bar_w * ratio), 4))


# ──────────────────────────────────────────────────────────────────────────────

class Goblin(Monster):
    attack_range = GOBLIN_RANGE
    exp_reward   = 8
    score_reward = 15

    def __init__(self, col, row):
        super().__init__("Goblin", GOBLIN_HP, 0, GOBLIN_ATK, GOBLIN_DEF, col, row)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 2
        ts = TILE_SIZE

        # Thân
        body_r = ts // 2 - 7
        pygame.draw.ellipse(surface, (0, 120, 0), (cx-body_r, cy-body_r+4, body_r*2, body_r*2-2))
        # Đầu
        head_r = ts // 2 - 10
        pygame.draw.circle(surface, (50, 160, 50), (cx, cy - head_r - 2), head_r)
        pygame.draw.circle(surface, (30, 120, 30), (cx, cy - head_r - 2), head_r, 1)
        # Tai nhọn
        pygame.draw.polygon(surface, (50, 160, 50), [
            (cx - head_r + 1, cy - head_r - 2),
            (cx - head_r - 5, cy - head_r - 8),
            (cx - head_r + 4, cy - head_r - 5),
        ])
        pygame.draw.polygon(surface, (50, 160, 50), [
            (cx + head_r - 1, cy - head_r - 2),
            (cx + head_r + 5, cy - head_r - 8),
            (cx + head_r - 4, cy - head_r - 5),
        ])
        # Mắt
        pygame.draw.circle(surface, (255, 80, 0), (cx-3, cy - head_r - 2), 2)
        pygame.draw.circle(surface, (255, 80, 0), (cx+3, cy - head_r - 2), 2)
        pygame.draw.circle(surface, (0, 0, 0), (cx-3, cy - head_r - 2), 1)
        pygame.draw.circle(surface, (0, 0, 0), (cx+3, cy - head_r - 2), 1)
        # Răng
        pygame.draw.line(surface, (220, 220, 220), (cx-2, cy - head_r + 1), (cx-2, cy - head_r + 4), 1)
        pygame.draw.line(surface, (220, 220, 220), (cx+2, cy - head_r + 1), (cx+2, cy - head_r + 4), 1)
        # Gậy
        pygame.draw.line(surface, (120, 80, 30), (cx+body_r-1, cy-body_r+4), (cx+body_r+5, cy-body_r-6), 2)


class Archer(Monster):
    attack_range = ARCHER_RANGE
    exp_reward   = 12
    score_reward = 20

    def __init__(self, col, row):
        super().__init__("Archer", ARCHER_HP, 0, ARCHER_ATK, ARCHER_DEF, col, row)

    def act(self, game_state):
        self._tick += 1
        player = game_state.player
        if not player.alive:
            return
        dist = self.distance_to(player)
        if dist <= self.attack_range:
            dmg = self.do_attack(player)
            game_state.add_log(f"Archer bắn Hero: -{dmg} HP")
        elif dist > self.attack_range + 2:
            self._step_toward(player, game_state.current_map)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 1
        ts = TILE_SIZE

        # Thân áo nâu
        body_r = ts // 2 - 7
        pygame.draw.ellipse(surface, (140, 80, 20), (cx-body_r, cy-body_r+5, body_r*2, body_r*2))
        # Đầu
        head_r = ts // 2 - 11
        pygame.draw.circle(surface, (200, 160, 100), (cx, cy - head_r - 2), head_r)
        # Mũ cao bồi
        pygame.draw.rect(surface, (80, 50, 10), (cx-head_r-2, cy-head_r*2-4, head_r*2+4, head_r+2))
        pygame.draw.rect(surface, (60, 35, 5), (cx-head_r-5, cy-head_r-2, head_r*2+10, 3))
        # Mắt
        pygame.draw.circle(surface, (50, 30, 0), (cx-3, cy-head_r-2), 2)
        pygame.draw.circle(surface, (50, 30, 0), (cx+3, cy-head_r-2), 2)
        # Cung
        bow_x = cx + body_r
        pygame.draw.arc(surface, (100, 60, 15),
                        pygame.Rect(bow_x-3, cy-body_r+2, 8, body_r*2-2), -1.2, 1.2, 2)
        pygame.draw.line(surface, (180, 180, 150), (bow_x+2, cy-body_r+5), (bow_x+2, cy+body_r-3), 1)
        # Mũi tên
        pygame.draw.line(surface, (180, 140, 60), (bow_x-2, cy), (bow_x+10, cy-3), 1)
        pygame.draw.polygon(surface, (180, 140, 60), [
            (bow_x+10, cy-3), (bow_x+8, cy), (bow_x+12, cy-1)
        ])


class Werewolf(Monster):
    attack_range = WEREWOLF_RANGE
    exp_reward   = 20
    score_reward = 35

    def __init__(self, col, row):
        super().__init__("Sói Rừng", WEREWOLF_HP, 0, WEREWOLF_ATK, WEREWOLF_DEF, col, row)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 2
        ts = TILE_SIZE

        # Thân màu xám tối
        body_r = ts // 2 - 6
        pygame.draw.ellipse(surface, (70, 70, 80), (cx-body_r, cy-body_r+6, body_r*2, body_r*2-4))
        # Đầu
        head_r = ts // 2 - 9
        pygame.draw.circle(surface, (90, 90, 100), (cx, cy - head_r - 3), head_r)
        # Tai nhọn
        pygame.draw.polygon(surface, (80, 80, 90), [
            (cx-head_r+1, cy-head_r*2-2),
            (cx-head_r-4, cy-head_r*2-10),
            (cx-2, cy-head_r*2),
        ])
        pygame.draw.polygon(surface, (80, 80, 90), [
            (cx+head_r-1, cy-head_r*2-2),
            (cx+head_r+4, cy-head_r*2-10),
            (cx+2, cy-head_r*2),
        ])
        # Mắt đỏ
        pygame.draw.circle(surface, (255, 0, 0), (cx-3, cy-head_r-3), 2)
        pygame.draw.circle(surface, (255, 0, 0), (cx+3, cy-head_r-3), 2)
        # Nanh
        pygame.draw.line(surface, (230, 230, 230), (cx-3, cy-head_r+2), (cx-3, cy-head_r+6), 2)
        pygame.draw.line(surface, (230, 230, 230), (cx+1, cy-head_r+2), (cx+1, cy-head_r+6), 2)
        # Vuốt
        for i in [-2, 0, 2]:
            pygame.draw.line(surface, (150, 150, 160), (cx-body_r+2+i, cy+body_r-3), (cx-body_r+i, cy+body_r+5), 1)


class SnowWolf(Monster):
    attack_range = SNOWWOLF_RANGE
    exp_reward   = 25
    score_reward = 45

    def __init__(self, col, row):
        super().__init__("Sói Tuyết", SNOWWOLF_HP, 0, SNOWWOLF_ATK, SNOWWOLF_DEF, col, row)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 2
        ts = TILE_SIZE

        body_r = ts // 2 - 6
        pygame.draw.ellipse(surface, (200, 215, 240), (cx-body_r, cy-body_r+6, body_r*2, body_r*2-4))
        head_r = ts // 2 - 9
        pygame.draw.circle(surface, (220, 235, 255), (cx, cy - head_r - 3), head_r)
        # Tai
        pygame.draw.polygon(surface, (210, 225, 245), [
            (cx-head_r+1, cy-head_r*2-2),
            (cx-head_r-4, cy-head_r*2-10),
            (cx-2, cy-head_r*2),
        ])
        pygame.draw.polygon(surface, (210, 225, 245), [
            (cx+head_r-1, cy-head_r*2-2),
            (cx+head_r+4, cy-head_r*2-10),
            (cx+2, cy-head_r*2),
        ])
        # Mắt xanh băng
        pygame.draw.circle(surface, (100, 200, 255), (cx-3, cy-head_r-3), 2)
        pygame.draw.circle(surface, (100, 200, 255), (cx+3, cy-head_r-3), 2)
        # Hơi thở lạnh
        for i in range(3):
            ox = cx + i * 3 - 3
            pygame.draw.circle(surface, (180, 220, 255), (ox, cy-head_r+3+i), 1)


class FireDemon(Monster):
    attack_range = FIREDEM_RANGE
    exp_reward   = 30
    score_reward = 55

    def __init__(self, col, row):
        super().__init__("Ác Quỷ", FIREDEM_HP, 0, FIREDEM_ATK, FIREDEM_DEF, col, row)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 2
        ts = TILE_SIZE

        # Ngọn lửa phía dưới
        for i in range(4):
            fx = cx + (i-2) * 5
            fh = 6 + (i % 2) * 4
            pygame.draw.ellipse(surface, (255, 80, 0), (fx-3, cy+4, 6, fh))

        body_r = ts // 2 - 7
        pygame.draw.ellipse(surface, (180, 40, 0), (cx-body_r, cy-body_r+5, body_r*2, body_r*2-2))
        # Đầu
        head_r = ts // 2 - 10
        pygame.draw.circle(surface, (210, 60, 0), (cx, cy - head_r - 2), head_r)
        # Sừng
        pygame.draw.polygon(surface, (150, 0, 0), [
            (cx - head_r + 1, cy - head_r - 3),
            (cx - head_r - 4, cy - head_r - 12),
            (cx - head_r + 5, cy - head_r - 5),
        ])
        pygame.draw.polygon(surface, (150, 0, 0), [
            (cx + head_r - 1, cy - head_r - 3),
            (cx + head_r + 4, cy - head_r - 12),
            (cx + head_r - 5, cy - head_r - 5),
        ])
        # Mắt vàng
        pygame.draw.circle(surface, (255, 220, 0), (cx-3, cy-head_r-2), 2)
        pygame.draw.circle(surface, (255, 220, 0), (cx+3, cy-head_r-2), 2)
        pygame.draw.circle(surface, (0,0,0), (cx-3, cy-head_r-2), 1)
        pygame.draw.circle(surface, (0,0,0), (cx+3, cy-head_r-2), 1)


class Boss(Monster):
    attack_range = BOSS_RANGE
    exp_reward   = 80
    score_reward = 200

    def __init__(self, col, row):
        super().__init__("BOSS", BOSS_HP, 50, BOSS_ATK, BOSS_DEF, col, row)
        self._turn_counter = 0

    def act(self, game_state):
        self._tick += 1
        self._turn_counter += 1
        player = game_state.player
        if not player.alive:
            return
        dist = self.distance_to(player)
        if self._turn_counter % 3 == 0 and dist <= self.attack_range + 1:
            actual = player.take_damage(self.attack * 2)
            game_state.add_log(f"☠ BOSS SMASH! Hero mất {actual} HP!")
        elif dist <= self.attack_range:
            dmg = self.do_attack(player)
            game_state.add_log(f"☠ BOSS tấn công: -{dmg} HP")
        else:
            self._step_toward(player, game_state.current_map)

    def _draw_body(self, surface, x, y):
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 1
        ts = TILE_SIZE

        # Aura đỏ rung
        aura_r = ts // 2 - 1
        phase = (self._tick // 3) % 6
        pygame.draw.circle(surface, (80, 0, 0), (cx, cy), aura_r + phase)

        # Thân to
        body_r = ts // 2 - 4
        pygame.draw.ellipse(surface, (150, 0, 0), (cx-body_r, cy-body_r+4, body_r*2, body_r*2-2))
        pygame.draw.ellipse(surface, (200, 30, 0), (cx-body_r+2, cy-body_r+5, body_r*2-4, body_r*2-6))
        # Đầu
        head_r = ts // 2 - 8
        pygame.draw.circle(surface, (180, 0, 0), (cx, cy - head_r - 2), head_r)
        pygame.draw.circle(surface, (220, 60, 0), (cx, cy - head_r - 2), head_r - 3)
        # Vương miện gai
        for i in range(5):
            angle = math.radians(-90 + i * 45)
            sx = cx + int(math.cos(angle) * (head_r - 1))
            sy = (cy - head_r - 2) + int(math.sin(angle) * (head_r - 1))
            ex = cx + int(math.cos(angle) * (head_r + 5))
            ey = (cy - head_r - 2) + int(math.sin(angle) * (head_r + 5))
            pygame.draw.line(surface, (255, 200, 0), (sx, sy), (ex, ey), 2)
        # Mắt phát sáng
        eye_phase = (self._tick // 4) % 2
        eye_col = (255, 255, 0) if eye_phase else (255, 200, 0)
        pygame.draw.circle(surface, eye_col, (cx-4, cy-head_r-2), 3)
        pygame.draw.circle(surface, eye_col, (cx+4, cy-head_r-2), 3)
        pygame.draw.circle(surface, (0,0,0), (cx-4, cy-head_r-2), 1)
        pygame.draw.circle(surface, (0,0,0), (cx+4, cy-head_r-2), 1)
        # Nhãn
        font = pygame.font.SysFont(None, 14)
        lbl  = font.render("BOSS", True, (255, 220, 0))
        surface.blit(lbl, (cx - lbl.get_width()//2, y + 1))


# ── Factory ───────────────────────────────────────────────────────────────────

def create_monster(kind, col, row):
    k = kind.lower()
    if k == "goblin":   return Goblin(col, row)
    if k == "archer":   return Archer(col, row)
    if k == "werewolf": return Werewolf(col, row)
    if k == "snowwolf": return SnowWolf(col, row)
    if k == "firedem":  return FireDemon(col, row)
    if k == "boss":     return Boss(col, row)
    raise ValueError(f"Loại quái không hợp lệ: {kind!r}")