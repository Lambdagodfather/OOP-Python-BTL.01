# settings.py — Hằng số toàn cục (phiên bản nâng cấp)

# Kích thước cửa sổ
SCREEN_WIDTH  = 960
SCREEN_HEIGHT = 720
TILE_SIZE     = 40
FPS           = 30

# Kích thước bản đồ
MAP_COLS = 18
MAP_ROWS = 15

# Màu sắc
COLOR_BLACK   = (0,   0,   0)
COLOR_WHITE   = (255, 255, 255)
COLOR_RED     = (200, 30,  30)
COLOR_GREEN   = (30,  180, 30)
COLOR_BLUE    = (30,  80,  200)
COLOR_YELLOW  = (220, 200, 0)
COLOR_GRAY    = (120, 120, 120)
COLOR_BROWN   = (139, 90,  43)
COLOR_CYAN    = (0,   210, 210)
COLOR_ORANGE  = (220, 120, 0)
COLOR_PURPLE  = (150, 0,   200)

# Tile types
TILE_GRASS  = 0
TILE_LAND   = 1
TILE_WATER  = 2
TILE_WALL   = 3
TILE_GATE   = 4
TILE_END    = 5
TILE_TREE   = 6   # cây (không đi được)
TILE_ROCK   = 7   # đá (không đi được)
TILE_SAND   = 8
TILE_SNOW   = 9
TILE_LAVA   = 10  # nham thạch (không đi được)
TILE_BRIDGE = 11  # cầu (đi được qua nước)
TILE_CHEST  = 12  # rương (đi được, trigger nhặt đồ)

TILE_COLOR = {
    TILE_GRASS:  (44,  120, 44),
    TILE_LAND:   (195, 165, 120),
    TILE_WATER:  (30,  100, 200),
    TILE_WALL:   (70,  70,  80),
    TILE_GATE:   (148, 0,   211),
    TILE_END:    (255, 215, 0),
    TILE_TREE:   (20,  90,  20),
    TILE_ROCK:   (100, 95,  90),
    TILE_SAND:   (220, 195, 120),
    TILE_SNOW:   (230, 240, 255),
    TILE_LAVA:   (220, 60,  0),
    TILE_BRIDGE: (160, 120, 60),
    TILE_CHEST:  (180, 140, 30),
}

TILE_WALKABLE = {
    TILE_GRASS:  True,
    TILE_LAND:   True,
    TILE_WATER:  False,
    TILE_WALL:   False,
    TILE_GATE:   True,
    TILE_END:    True,
    TILE_TREE:   False,
    TILE_ROCK:   False,
    TILE_SAND:   True,
    TILE_SNOW:   True,
    TILE_LAVA:   False,
    TILE_BRIDGE: True,
    TILE_CHEST:  True,
}

# ─── Map Data 18x15 ───────────────────────────────────────────────────────────
# Ký hiệu: 0=grass,1=land,2=water,3=wall,4=gate,5=END,6=tree,7=rock,8=sand,9=snow,10=lava,11=bridge,12=chest

W = TILE_WALL
G = TILE_GRASS
L = TILE_LAND
Wa= TILE_WATER
T = TILE_TREE
R = TILE_ROCK
S = TILE_SAND
Sn= TILE_SNOW
Lv= TILE_LAVA
B = TILE_BRIDGE
Gt= TILE_GATE
En= TILE_END
C = TILE_CHEST

MAP_DATA = [
    # ── MAP 0: Làng xuất phát ──────────────────────────────────
    [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W, G, G, G, G, T, T, G, G, G, G, G, G, G, T, T, G, W],
        [W, G, G, L, L, L, G, G, W, W, W, G, G, G, G, G, G, W],
        [W, G, L, L, L, L, L, G, W, G, W, G, C, G, G, G, G, W],
        [W, G, L, L, G, G, L, G, W, G, W, G, G, G, T, T, G, W],
        [W, G, G, L, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, T, G, G, G, G, Wa,Wa,Wa,Wa,G, G, R, R, G, G, G, W],
        [W, T, G, G, G, G, Wa,Wa,Wa,Wa,G, G, R, G, G, G, G, W],
        [W, G, G, G, G, G, G, B, G, G, G, G, G, G, G, G, G, W],
        [W, G, R, R, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, T, T, G, W],
        [W, G, G, T, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, G,Gt, G, W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ],
    # ── MAP 1: Đồng Bằng ──────────────────────────────────────
    [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W, S, S, S, S, S, S, G, G, G, G, G, T, T, T, G, G, W],
        [W, S, S, G, G, G, S, G, G, G, G, G, T, G, T, G, G, W],
        [W, S, G, G, G, G, G, G, R, R, R, G, G, G, G, G, G, W],
        [W, S, G, G, G, G, G, G, G, G, R, G, G, G, G, G, G, W],
        [W, G, G, Wa,Wa,Wa,Wa,Wa,B, G, G, G, G, G, G, C, G, W],
        [W, G, G, Wa,G, G, G, Wa,G, G, G, G, G, G, G, G, G, W],
        [W, G, G, Wa,Wa,Wa,Wa,Wa,G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, T, T, G, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, R, R, G, G, G, R, G, G, G, G, W],
        [W, G, G, G, G, G, G, R, G, G, G, G, R, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G,Gt, G, G, W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ],
    # ── MAP 2: Rừng Tối ──────────────────────────────────────
    [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W, G, G, G, T, G, G, G, G, T, T, T, T, G, G, G, G, W],
        [W, G, G, G, T, G, G, G, G, T, G, G, T, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, T, G, G, C, G, W],
        [W, T, G, G, G, G, R, R, R, G, G, G, T, G, G, G, G, W],
        [W, T, G, G, G, G, G, G, G, G, G, G, G, G, T, T, G, W],
        [W, G, G, G, Wa,Wa,Wa,B, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, Wa,G, Wa,G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, Wa,Wa,Wa,G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, R, R, G, G, G, G, W],
        [W, T, T, G, G, G, G, G, G, G, G, R, G, G, G, G, T, W],
        [W, T, G, G, G, G, G, G, G, G, G, G, G, G, G, G, T, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G,Gt, G, G, W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ],
    # ── MAP 3: Núi Tuyết ─────────────────────────────────────
    [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn, R, R,Sn,Sn,Sn,Sn,Sn, R, R,Sn,Sn,Sn, C,Sn,Sn,W],
        [W,Sn, R,Sn,Sn,Sn,Sn,Sn,Sn,Sn, R,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn, R,Sn,Sn,Sn,Sn,Sn,Sn, R,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn, W, W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn, W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn, R,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn, R,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn, R, R,Sn,Sn,Sn,Sn, R,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn, R, R,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,W],
        [W,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Sn,Gt,Sn,Sn,W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ],
    # ── MAP 4: Ngục Lửa (BOSS cuối) ──────────────────────────
    [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, W],
        [W, S, S, S,Lv,Lv, S, S, S,Lv,Lv, S, S,Lv, C, S, S, W],
        [W, S, S, S, S, S, S, S, S,Lv, S, S, S,Lv, S, S, S, W],
        [W, S, S,Lv,Lv, S, S, S,Lv,Lv, S, S,Lv,Lv, S, S, S, W],
        [W, S, S, S, S, S, S,Lv,Lv,Lv, S, S, S,Lv, S, S, S, W],
        [W, S, S, S,Lv,Lv, S, S, S, S, S,Lv, S, S, S, S, S, W],
        [W, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, W],
        [W, S, S,Lv,Lv, S, S, S,Lv,Lv, S, S, S, S, S, S, S, W],
        [W, S, S, S, S, S,Lv,Lv,Lv,Lv, S, S, S, S, S, S, S, W],
        [W, S, S, S,Lv, S, S, S, S, S, S,Lv, S, S, S, S, S, W],
        [W, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, S, W],
        [W, S,Lv, S, S,Lv,Lv, S, S,Lv, S, S,Lv,Lv, S, S, S, W],
        [W, S, S, S, S, S, S, S, S, S, S, S, S, S, En, S, S, W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ],
]

# Vị trí spawn player khi vào mỗi map (col, row)
PLAYER_SPAWN = [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1)]

# Spawn quái [(col, row, loại), ...]
MONSTER_SPAWN = [
    # Map 0 — Làng
    [(7, 3, "goblin"), (10, 6, "goblin"), (5, 9, "archer"), (13, 11, "goblin")],
    # Map 1 — Đồng Bằng
    [(3, 3, "goblin"), (9, 2, "archer"), (12, 7, "goblin"), (6, 10, "archer"), (14, 11, "goblin")],
    # Map 2 — Rừng Tối
    [(5, 2, "goblin"), (11, 4, "archer"), (8, 9, "werewolf"), (14, 6, "archer"), (4, 12, "goblin")],
    # Map 3 — Núi Tuyết
    [(5, 2, "snowwolf"), (11, 3, "archer"), (8, 6, "snowwolf"), (3, 9, "archer"), (12, 10, "snowwolf"), (7, 12, "archer")],
    # Map 4 — Ngục Lửa
    [(5, 3, "firedem"), (10, 4, "firedem"), (8, 7, "firedem"), (4, 10, "archer"), (12, 9, "firedem"), (9, 12, "boss")],
]

# Thống số nhân vật mặc định
PLAYER_HP   = 120
PLAYER_MP   = 60
PLAYER_ATK  = 18
PLAYER_DEF  = 5

# Monster stats
GOBLIN_HP=35;  GOBLIN_ATK=10;  GOBLIN_DEF=2;  GOBLIN_RANGE=1
ARCHER_HP=25;  ARCHER_ATK=14;  ARCHER_DEF=2;  ARCHER_RANGE=4
BOSS_HP=150;   BOSS_ATK=28;    BOSS_DEF=10;   BOSS_RANGE=2
WEREWOLF_HP=60; WEREWOLF_ATK=18; WEREWOLF_DEF=4; WEREWOLF_RANGE=1
SNOWWOLF_HP=70; SNOWWOLF_ATK=20; SNOWWOLF_DEF=6; SNOWWOLF_RANGE=1
FIREDEM_HP=80;  FIREDEM_ATK=22;  FIREDEM_DEF=8;  FIREDEM_RANGE=1

MAP_PIXEL_W = MAP_COLS * TILE_SIZE
MAP_PIXEL_H = MAP_ROWS * TILE_SIZE

# ─── Equipment / Item definitions ────────────────────────────────────────────
# name, atk_bonus, def_bonus, hp_bonus, desc, rarity (0=common,1=rare,2=epic,3=legendary)
EQUIPMENT_TABLE = {
    # Map 0 drops (common)
    "rusty_sword":    {"name": "Kiếm Rỉ Sét",    "atk": 3,  "def": 0,  "hp": 0,  "rarity": 0},
    "leather_helm":   {"name": "Mũ Da",           "atk": 0,  "def": 2,  "hp": 5,  "rarity": 0},
    "herb_potion":    {"name": "Thuốc Lá",        "atk": 0,  "def": 0,  "hp": 20, "rarity": 0},
    # Map 1 drops (common–rare)
    "iron_sword":     {"name": "Kiếm Sắt",        "atk": 6,  "def": 0,  "hp": 0,  "rarity": 1},
    "iron_shield":    {"name": "Khiên Sắt",       "atk": 0,  "def": 4,  "hp": 10, "rarity": 1},
    "archer_gloves":  {"name": "Găng Xạ Thủ",    "atk": 4,  "def": 1,  "hp": 0,  "rarity": 1},
    # Map 2 drops (rare)
    "steel_blade":    {"name": "Lưỡi Thép",       "atk": 10, "def": 0,  "hp": 0,  "rarity": 1},
    "wolf_armor":     {"name": "Giáp Sói",        "atk": 2,  "def": 7,  "hp": 15, "rarity": 1},
    "swift_boots":    {"name": "Giày Nhanh",      "atk": 3,  "def": 3,  "hp": 10, "rarity": 1},
    # Map 3 drops (epic)
    "frost_blade":    {"name": "Kiếm Băng Giá",   "atk": 15, "def": 2,  "hp": 0,  "rarity": 2},
    "snow_cloak":     {"name": "Áo Tuyết",        "atk": 0,  "def": 10, "hp": 20, "rarity": 2},
    "blizzard_ring":  {"name": "Nhẫn Bão Tuyết",  "atk": 8,  "def": 5,  "hp": 15, "rarity": 2},
    # Map 4 drops (legendary)
    "inferno_sword":  {"name": "Kiếm Địa Ngục",   "atk": 25, "def": 0,  "hp": 0,  "rarity": 3},
    "dragon_scale":   {"name": "Vảy Rồng",        "atk": 5,  "def": 18, "hp": 30, "rarity": 3},
    "phoenix_crown":  {"name": "Vương Miện Phượng","atk": 12, "def": 8,  "hp": 25, "rarity": 3},
}

# Mỗi map: [(loại quái, item_id), ...] — drop khi giết
MAP_DROPS = [
    # map 0
    {"goblin": ["rusty_sword", "leather_helm", "herb_potion"],
     "archer":  ["herb_potion", "leather_helm"]},
    # map 1
    {"goblin": ["iron_sword", "herb_potion"],
     "archer":  ["archer_gloves", "iron_shield"]},
    # map 2
    {"goblin": ["steel_blade", "herb_potion"],
     "archer":  ["swift_boots", "wolf_armor"],
     "werewolf":["wolf_armor", "steel_blade"]},
    # map 3
    {"archer":    ["frost_blade", "snow_cloak"],
     "snowwolf":  ["snow_cloak", "blizzard_ring"]},
    # map 4
    {"firedem":   ["inferno_sword", "dragon_scale"],
     "archer":    ["blizzard_ring"],
     "boss":      ["inferno_sword", "dragon_scale", "phoenix_crown"]},
]

RARITY_COLOR = {
    0: (200, 200, 200),   # common — gray
    1: (80,  160, 255),   # rare — blue
    2: (180, 60,  255),   # epic — purple
    3: (255, 180, 0),     # legendary — gold
}
RARITY_NAME = {0: "Thường", 1: "Hiếm", 2: "Sử Thi", 3: "Huyền Thoại"}