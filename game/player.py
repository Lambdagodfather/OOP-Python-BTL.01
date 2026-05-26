# player.py — Player với hệ thống trang bị

from __future__ import annotations
import pygame
import math
from entity import Entity
from settings import TILE_SIZE, PLAYER_HP, PLAYER_MP, PLAYER_ATK, PLAYER_DEF


class Player(Entity):
    def __init__(self, col, row):
        super().__init__("Hero", PLAYER_HP, PLAYER_MP, PLAYER_ATK, PLAYER_DEF, col, row)
        self.score        = 0
        self.level        = 1
        self.exp          = 0
        self.exp_next     = 25
        self._move_dx     = 0
        self._move_dy     = 0
        self._want_attack = False
        self._tick        = 0
        # Trang bị đang mặc: dict slot -> equipment_id
        self.equipment: dict[str, str] = {}   # slot: "weapon"|"armor"|"accessory"
        # Kho đồ (tối đa 12)
        self.inventory: list[str] = []
        # Thông báo nhận item (hiện vài giây)
        self.item_popup: str | None = None
        self.item_popup_timer: int  = 0

    # ── Input ────────────────────────────────────────────────────────────

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self._move_dx, self._move_dy = 0, -1
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self._move_dx, self._move_dy = 0, 1
            elif event.key in (pygame.K_LEFT, pygame.K_a):
                self._move_dx, self._move_dy = -1, 0
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                self._move_dx, self._move_dy = 1, 0
            elif event.key == pygame.K_SPACE:
                self._want_attack = True

    # ── Act ──────────────────────────────────────────────────────────────

    def act(self, game_state):
        self._tick += 1
        if self.item_popup_timer > 0:
            self.item_popup_timer -= 1
            if self.item_popup_timer == 0:
                self.item_popup = None

        current_map = game_state.current_map
        if self._want_attack:
            self._do_attack_nearby(game_state)
        elif self._move_dx != 0 or self._move_dy != 0:
            new_col = self.col + self._move_dx
            new_row = self.row + self._move_dy
            if current_map.is_walkable(new_col, new_row):
                self.move_to(new_col, new_row)
        self._move_dx = self._move_dy = 0
        self._want_attack = False

    def _do_attack_nearby(self, game_state):
        target = None
        min_dist = float("inf")
        for monster in game_state.current_map.monsters:
            if not monster.alive:
                continue
            d = self.distance_to(monster)
            if d <= 1 and d < min_dist:
                min_dist = d
                target = monster
        if target:
            dmg = self.do_attack(target)
            game_state.add_log(f"Hero tấn công {target.name}: -{dmg} HP")
            if not target.alive:
                self.gain_exp(target.exp_reward)
                self.score += target.score_reward
                game_state.add_log(f"★ {target.name} bị tiêu diệt! +{target.exp_reward} EXP")
                # Drop trang bị
                drop = game_state.get_drop(target, game_state.map_index)
                if drop:
                    self._receive_item(drop, game_state)

    # ── Equipment ────────────────────────────────────────────────────────

    def _receive_item(self, item_id: str, game_state) -> None:
        from settings import EQUIPMENT_TABLE, RARITY_NAME
        item = EQUIPMENT_TABLE.get(item_id)
        if not item:
            return
        # Đặc biệt: potion dùng ngay
        if item_id == "herb_potion":
            self.heal(item["hp"])
            game_state.add_log(f"🌿 Dùng Thuốc Lá: +{item['hp']} HP")
            self.item_popup = f"Thuốc Lá +{item['hp']} HP"
            self.item_popup_timer = 120
            return
        # Tự động trang bị nếu tốt hơn
        slot = self._get_slot(item)
        current = self.equipment.get(slot)
        if current is None:
            self._equip(item_id, item, game_state)
        else:
            cur_item = EQUIPMENT_TABLE[current]
            if (item["atk"] + item["def"] + item["hp"] >
                    cur_item["atk"] + cur_item["def"] + cur_item["hp"]):
                self._unequip(slot, cur_item)
                self._equip(item_id, item, game_state)
            else:
                game_state.add_log(f"[{item['name']}] vào túi đồ")
                if len(self.inventory) < 12:
                    self.inventory.append(item_id)

    def _equip(self, item_id, item, game_state):
        from settings import RARITY_NAME
        slot = self._get_slot(item)
        self.equipment[slot] = item_id
        self.attack  += item["atk"]
        self.defense += item["def"]
        self.max_hp  += item["hp"]
        self.hp      = min(self.hp + item["hp"], self.max_hp)
        rname = RARITY_NAME[item["rarity"]]
        game_state.add_log(f"⚔ Trang bị [{item['name']}] ({rname})")
        self.item_popup       = f"⚔ {item['name']} ({rname})"
        self.item_popup_timer = 150

    def _unequip(self, slot, item):
        self.attack  -= item["atk"]
        self.defense -= item["def"]
        self.max_hp  -= item["hp"]
        self.hp       = min(self.hp, self.max_hp)

    @staticmethod
    def _get_slot(item):
        if item["atk"] >= item["def"] and item["atk"] >= item["hp"] // 5:
            return "weapon"
        if item["def"] >= item["atk"]:
            return "armor"
        return "accessory"

    # ── Level ────────────────────────────────────────────────────────────

    def gain_exp(self, amount):
        self.exp += amount
        while self.exp >= self.exp_next:
            self.exp -= self.exp_next
            self._level_up()

    def _level_up(self):
        self.level   += 1
        self.max_hp  += 15
        self.hp       = self.max_hp
        self.max_mp  += 8
        self.mp       = self.max_mp
        self.attack  += 3
        self.defense += 1
        self.exp_next = int(self.exp_next * 1.6)

    # ── Draw ─────────────────────────────────────────────────────────────

    def draw(self, surface, offset_x=0, offset_y=0):
        x  = self.col * TILE_SIZE + offset_x
        y  = self.row * TILE_SIZE + offset_y
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2 + 2
        ts = TILE_SIZE

        # Shadow
        pygame.draw.ellipse(surface, (0, 0, 0),
                            (cx - 10, cy + ts//2 - 7, 20, 6))

        # Thân (áo giáp xanh)
        body_r = ts // 2 - 7
        pygame.draw.ellipse(surface, (30, 70, 180), (cx-body_r, cy-body_r+5, body_r*2, body_r*2-2))
        pygame.draw.ellipse(surface, (50, 100, 220), (cx-body_r+2, cy-body_r+7, body_r*2-4, body_r*2-6))

        # Đầu
        head_r = ts // 2 - 11
        pygame.draw.circle(surface, (220, 185, 140), (cx, cy - head_r - 2), head_r)
        # Tóc
        pygame.draw.arc(surface, (60, 35, 10),
                        pygame.Rect(cx-head_r, cy-head_r*2-5, head_r*2, head_r+2),
                        0, math.pi, 3)
        # Mắt
        pygame.draw.circle(surface, (50, 30, 10), (cx-3, cy-head_r-2), 2)
        pygame.draw.circle(surface, (50, 30, 10), (cx+3, cy-head_r-2), 2)

        # Kiếm (nếu có vũ khí)
        if "weapon" in self.equipment:
            sword_col = (180, 180, 200)
            blade_x = cx - body_r - 4
            pygame.draw.line(surface, sword_col, (blade_x, cy - body_r + 6), (blade_x, cy + body_r - 2), 2)
            pygame.draw.line(surface, (150, 110, 40), (blade_x-4, cy - body_r + 10), (blade_x+4, cy - body_r + 10), 2)
        else:
            # Gậy gỗ
            pygame.draw.line(surface, (120, 80, 30), (cx-body_r-2, cy-body_r+5), (cx-body_r-2, cy+body_r-2), 2)

        # Khiên (nếu có giáp)
        if "armor" in self.equipment:
            shield_x = cx + body_r + 2
            pygame.draw.polygon(surface, (80, 80, 180), [
                (shield_x, cy-body_r+5),
                (shield_x+7, cy-body_r+9),
                (shield_x+7, cy+body_r-6),
                (shield_x, cy+body_r-2),
            ])
            pygame.draw.polygon(surface, (120, 120, 220), [
                (shield_x, cy-body_r+5),
                (shield_x+7, cy-body_r+9),
                (shield_x+7, cy+body_r-6),
                (shield_x, cy+body_r-2),
            ], 1)

        # Popup nhận item
        if self.item_popup and self.item_popup_timer > 0:
            alpha = min(255, self.item_popup_timer * 4)
            font  = pygame.font.SysFont("consolas", 13, bold=True)
            lbl   = font.render(self.item_popup, True, (255, 220, 60))
            float_y = y - 10 - (150 - self.item_popup_timer) // 8
            surface.blit(lbl, (cx - lbl.get_width()//2, float_y))