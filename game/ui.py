# ui.py — Vẽ HUD (thanh HP/MP, điểm, log chiến đấu, thông báo)

import pygame
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, MAP_COLS, MAP_ROWS,
    COLOR_BLACK, COLOR_WHITE, COLOR_RED, COLOR_GREEN,
    COLOR_BLUE, COLOR_YELLOW, COLOR_GRAY,
)

# Khu vực bản đồ
MAP_PIXEL_W = MAP_COLS * TILE_SIZE   # 480
MAP_PIXEL_H = MAP_ROWS * TILE_SIZE   # 480

# Khu vực HUD bên phải
HUD_X     = MAP_PIXEL_W
HUD_W     = SCREEN_WIDTH - MAP_PIXEL_W   # 160
HUD_H     = SCREEN_HEIGHT


class HUD:
    """
    Vẽ toàn bộ UI ngoài bản đồ:
      - Thanh HP / MP
      - Điểm số, cấp độ, EXP
      - Số quái còn lại
      - Phím tắt
      - Log chiến đấu (tối đa 8 dòng gần nhất)
    """

    FONT_SIZE_BIG   = 18
    FONT_SIZE_SMALL = 14
    LOG_MAX         = 8

    def __init__(self):
        pygame.font.init()
        self.font_big   = pygame.font.SysFont("consolas", self.FONT_SIZE_BIG, bold=True)
        self.font_small = pygame.font.SysFont("consolas", self.FONT_SIZE_SMALL)
        self.logs: list[str] = []

    # ── API công khai ─────────────────────────────────────────────────────

    def add_log(self, message: str) -> None:
        self.logs.append(message)
        if len(self.logs) > self.LOG_MAX:
            self.logs.pop(0)

    def draw(self, surface: pygame.Surface, game_state) -> None:
        """Vẽ toàn bộ HUD lên surface."""
        # Nền HUD
        pygame.draw.rect(surface, (20, 20, 30),
                         pygame.Rect(HUD_X, 0, HUD_W, HUD_H))
        pygame.draw.line(surface, COLOR_GRAY, (HUD_X, 0), (HUD_X, HUD_H), 2)

        player  = game_state.player
        cur_map = game_state.current_map

        y = 10
        y = self._draw_title(surface, y)
        y = self._draw_bar(surface, y, "HP",
                           player.hp, player.max_hp, COLOR_RED)
        y = self._draw_bar(surface, y, "MP",
                           player.mp, player.max_mp, COLOR_BLUE)
        y = self._draw_stats(surface, y, player)
        y = self._draw_map_info(surface, y, game_state, cur_map)
        y = self._draw_keys(surface, y)
        self._draw_log(surface, game_state)

    # ── Thành phần riêng lẻ ──────────────────────────────────────────────

    def _draw_title(self, surface, y: int) -> int:
        label = self.font_big.render("SimpleRPG", True, COLOR_YELLOW)
        surface.blit(label, (HUD_X + (HUD_W - label.get_width()) // 2, y))
        return y + label.get_height() + 6

    def _draw_bar(self, surface, y: int,
                  name: str, val: int, max_val: int, color) -> int:
        # Nhãn
        lbl = self.font_small.render(f"{name}: {val}/{max_val}", True, COLOR_WHITE)
        surface.blit(lbl, (HUD_X + 4, y))
        y += lbl.get_height() + 1
        # Thanh nền
        bar_rect = pygame.Rect(HUD_X + 4, y, HUD_W - 8, 10)
        pygame.draw.rect(surface, (60, 60, 60), bar_rect)
        # Thanh giá trị
        fill_w = int((HUD_W - 8) * (val / max_val)) if max_val else 0
        fill_rect = pygame.Rect(HUD_X + 4, y, fill_w, 10)
        pygame.draw.rect(surface, color, fill_rect)
        pygame.draw.rect(surface, COLOR_WHITE, bar_rect, 1)
        return y + 16

    def _draw_stats(self, surface, y: int, player) -> int:
        lines = [
            f"Lv {player.level}  EXP {player.exp}/{player.exp_next}",
            f"ATK {player.attack}   DEF {player.defense}",
            f"Score: {player.score}",
        ]
        for line in lines:
            lbl = self.font_small.render(line, True, COLOR_WHITE)
            surface.blit(lbl, (HUD_X + 4, y))
            y += lbl.get_height() + 3
        return y + 6

    def _draw_map_info(self, surface, y: int, game_state, cur_map) -> int:
        alive = len(cur_map.alive_monsters())
        lines = [
            f"Map: {game_state.map_index + 1}/{len(game_state.maps)}",
            f"Quai con lai: {alive}",
        ]
        for line in lines:
            col = (200, 200, 100) if "Quai" in line else COLOR_WHITE
            lbl = self.font_small.render(line, True, col)
            surface.blit(lbl, (HUD_X + 4, y))
            y += lbl.get_height() + 3
        return y + 8

    def _draw_keys(self, surface, y: int) -> int:
        keys = [
            "WASD/Mui ten",
            "  - Di chuyen",
            "SPACE - Tan cong",
            "ESC   - Thoat",
        ]
        lbl = self.font_small.render("--- Phim tat ---", True, COLOR_GRAY)
        surface.blit(lbl, (HUD_X + 4, y))
        y += lbl.get_height() + 2
        for k in keys:
            lbl = self.font_small.render(k, True, (160, 160, 160))
            surface.blit(lbl, (HUD_X + 4, y))
            y += lbl.get_height() + 1
        return y + 8

    def _draw_log(self, surface, game_state) -> None:
        """Log chiến đấu ở cuối HUD."""
        logs = game_state.combat_log[-self.LOG_MAX:]
        base_y = SCREEN_HEIGHT - (len(logs) + 1) * (self.FONT_SIZE_SMALL + 2) - 4
        header = self.font_small.render("-- Combat Log --", True, COLOR_GRAY)
        surface.blit(header, (HUD_X + 2, base_y))
        base_y += self.FONT_SIZE_SMALL + 4
        for msg in logs:
            rendered = self.font_small.render(msg[:22], True, (200, 200, 200))
            surface.blit(rendered, (HUD_X + 2, base_y))
            base_y += self.FONT_SIZE_SMALL + 2


# ── Màn hình thông báo ─────────────────────────────────────────────────────

def draw_overlay(surface: pygame.Surface, title: str, subtitle: str = "") -> None:
    """
    Vẽ overlay mờ toàn màn hình với tiêu đề (dùng cho WIN / GAME OVER).
    """
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    surface.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont("consolas", 48, bold=True)
    font_sm  = pygame.font.SysFont("consolas", 24)

    t = font_big.render(title, True, COLOR_YELLOW)
    surface.blit(t, ((SCREEN_WIDTH - t.get_width()) // 2,
                     SCREEN_HEIGHT // 2 - 60))
    if subtitle:
        s = font_sm.render(subtitle, True, COLOR_WHITE)
        surface.blit(s, ((SCREEN_WIDTH - s.get_width()) // 2,
                         SCREEN_HEIGHT // 2 + 10))