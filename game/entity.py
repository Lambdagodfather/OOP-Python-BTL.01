# entity.py — Lớp trừu tượng Entity

from abc import ABC, abstractmethod


class Entity(ABC):
    def __init__(self, name, hp, mp, attack, defense, col, row):
        self.name    = name
        self.max_hp  = hp
        self.hp      = hp
        self.max_mp  = mp
        self.mp      = mp
        self.attack  = attack
        self.defense = defense
        self.col     = col
        self.row     = row
        self.alive   = True

    def take_damage(self, raw_damage):
        actual = max(1, raw_damage - self.defense)
        self.hp = max(0, self.hp - actual)
        if self.hp == 0:
            self.alive = False
        return actual

    def do_attack(self, target):
        return target.take_damage(self.attack)

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)

    def use_mp(self, amount):
        if self.mp >= amount:
            self.mp -= amount
            return True
        return False

    def move_to(self, col, row):
        self.col = col
        self.row = row

    def distance_to(self, other):
        return max(abs(self.col - other.col), abs(self.row - other.row))

    @abstractmethod
    def act(self, game_state):
        ...

    @abstractmethod
    def draw(self, surface, offset_x=0, offset_y=0):
        ...

    def __repr__(self):
        return (f"<{self.__class__.__name__} '{self.name}' "
                f"HP={self.hp}/{self.max_hp} pos=({self.col},{self.row})>")