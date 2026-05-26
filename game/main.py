# main.py — Game controller nâng cấp với camera, drop system

import sys
import pygame

from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    MAP_PIXEL_W, MAP_PIXEL_H,
    PLAYER_SPAWN, MAP_DATA,
    COLOR_BLACK, MAP_COLS, MAP_ROWS, TILE_SIZE,
)
from player import Player
from map    import Map, get_drop_for
from ui     import HUD, draw_overlay

MAP_THEMES = [
    {"name": "Làng Xuất Phát"},
    {"name": "Đồng Bằng"},
    {"name": "Rừng Tối"},
    {"name": "Núi Tuyết"},
    {"name": "Ngục Lửa"},
]

MAP_PIXEL_W = MAP_COLS * TILE_SIZE
MAP_PIXEL_H = MAP_ROWS * TILE_SIZE

# Vùng bản đồ hiển thị
VIEW_COLS  = MAP_COLS
VIEW_ROWS  = MAP_ROWS


class GameState:
    def __init__(self, maps, map_index, player):
        self.maps        = maps
        self.map_index   = map_index
        self.player      = player
        self.combat_log: list[str] = []
        self.game_over   = False
        self.victory     = False

    @property
    def current_map(self) -> Map:
        return self.maps[self.map_index]

    def add_log(self, msg):
        self.combat_log.append(msg)
        if len(self.combat_log) > 60:
            self.combat_log.pop(0)

    def get_drop(self, monster, map_index):
        return get_drop_for(monster, map_index)


class Game:
    TURN_DELAY_MS = 150

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("SimpleRPG v2 — OOP Nâng Cấp")
        self.clock  = pygame.time.Clock()
        self.hud    = HUD()
        self._init_state()

    def _init_state(self):
        self.maps   = [Map(i) for i in range(len(MAP_DATA))]
        spawn       = PLAYER_SPAWN[0]
        self.player = Player(col=spawn[0], row=spawn[1])
        self.state  = GameState(self.maps, map_index=0, player=self.player)
        self._monster_timer  = 0
        self._level_up_flash = 0

    def run(self):
        while True:
            dt = self.clock.tick(FPS)
            self._handle_events()
            if not self.state.game_over and not self.state.victory:
                self._update(dt)
            self._draw()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self._quit()
            if (self.state.game_over or self.state.victory):
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    self._init_state()
                continue
            prev_pos = (self.player.col, self.player.row)
            self.player.handle_event(event)

    def _update(self, dt):
        prev_col, prev_row = self.player.col, self.player.row
        prev_level = self.player.level

        self.player.act(self.state)

        if self.player.level > prev_level:
            self._level_up_flash = 60
            self.state.add_log(f"✦ Lên cấp {self.player.level}! Toàn bộ HP/MP hồi!")

        player_moved = (self.player.col != prev_col or self.player.row != prev_row)

        if not self.player.alive:
            self.state.game_over = True
            self.state.add_log("Hero đã ngã xuống...")
            return

        if self.state.current_map.is_gate(self.player.col, self.player.row):
            self._change_map(self.state.map_index + 1)
            return

        if self.state.current_map.is_end(self.player.col, self.player.row):
            self.state.victory = True
            self.state.add_log("🏆 Chúc mừng! Bạn đã chiến thắng!")
            return

        if player_moved:
            self._monster_timer += dt
            if self._monster_timer >= self.TURN_DELAY_MS:
                self._monster_timer = 0
                self.state.current_map.update_monsters(self.state)
                if not self.player.alive:
                    self.state.game_over = True

        if self._level_up_flash > 0:
            self._level_up_flash -= 1

    def _draw(self):
        self.screen.fill(COLOR_BLACK)

        # Vẽ bản đồ
        self.state.current_map.draw(self.screen, offset_x=0, offset_y=0)

        # Level-up flash
        if self._level_up_flash > 0:
            flash = pygame.Surface((MAP_PIXEL_W, MAP_PIXEL_H), pygame.SRCALPHA)
            alpha = int(self._level_up_flash * 3)
            flash.fill((255, 255, 100, min(120, alpha)))
            self.screen.blit(flash, (0, 0))

        self.player.draw(self.screen)
        self.hud.draw(self.screen, self.state)

        if self.state.game_over:
            draw_overlay(self.screen, "GAME OVER",
                         "Enter = Chơi lại  |  ESC = Thoát",
                         self.state.map_index)
        elif self.state.victory:
            draw_overlay(self.screen, "CHIẾN THẮNG!",
                         f"Score: {self.player.score}  |  Enter = Chơi lại",
                         self.state.map_index)

        # Minimap
        self._draw_minimap()

        pygame.display.flip()

    def _draw_minimap(self):
        """Minimap nhỏ ở góc trên phải bản đồ."""
        mm_w, mm_h = MAP_COLS * 4, MAP_ROWS * 4
        mm_x = MAP_PIXEL_W - mm_w - 4
        mm_y = 4
        pygame.draw.rect(self.screen, (0, 0, 0), (mm_x - 1, mm_y - 1, mm_w + 2, mm_h + 2))
        cur = self.state.current_map
        from settings import TILE_COLOR, TILE_WALL, TILE_WATER, TILE_LAVA, TILE_TREE, TILE_ROCK
        for row in cur.tiles:
            for tile in row:
                tc = TILE_COLOR.get(tile.tile_type, (50, 50, 50))
                pygame.draw.rect(self.screen, tc,
                                 (mm_x + tile.col * 4, mm_y + tile.row * 4, 4, 4))
        # Quái
        for m in cur.alive_monsters():
            pygame.draw.rect(self.screen, (220, 40, 40),
                             (mm_x + m.col * 4 + 1, mm_y + m.row * 4 + 1, 2, 2))
        # Player
        p = self.player
        pygame.draw.rect(self.screen, (80, 180, 255),
                         (mm_x + p.col * 4 + 1, mm_y + p.row * 4 + 1, 2, 2))

    def _change_map(self, new_index):
        if new_index >= len(self.maps):
            self.state.victory = True
            return
        self.state.map_index = new_index
        spawn = PLAYER_SPAWN[new_index]
        self.player.move_to(spawn[0], spawn[1])
        theme = MAP_THEMES[new_index] if new_index < len(MAP_THEMES) else {"name": "???"}
        self.state.add_log(f"→ Vào {theme['name']}!")

    @staticmethod
    def _quit():
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().run()