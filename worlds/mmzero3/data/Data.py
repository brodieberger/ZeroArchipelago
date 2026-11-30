# Fields to be read from gAp and gApSeedConfig.
# EWRAM address minus 0x02000000

# gAp.ready reads AP_READY once the game has booted, and gAp.version reads AP_VERSION.
AP_READY = 0x335A5041      # Spells out 'APZ3' in little endian
AP_VERSION = 26

# Constants from ap.h and constants/constants.h
AP_TALLY_NONE = 255
AP_TALLY_KIND_SHIFT = 5
AP_TALLY_LEGACY = 16
AP_TALLY_DISK = 0
AP_TALLY_ITEM = 1
AP_TALLY_LIFE = 2
AP_TALLY_BOSS = 3
AP_KILL_REQUESTED = 1
AP_TAKEN_BYTE = 8
AP_TAKEN_SUBTANK1 = 1
AP_TAKEN_SUBTANK2 = 2
AP_LOC_SUBTANK_1 = 221
AP_LOC_SUBTANK_2 = 222
AP_ITEM_DISK_FIRST = 1
AP_ITEM_DISK_LAST = 180
AP_DISK_BYTES = 45
AP_UNLOCK_BYTE = 12
AP_MAX_LOCATION_ID = 792
AP_SELECT_CYCLE_SUB_WEAPON = 0
AP_SELECT_CYCLE_MAIN_WEAPON = 1
AP_SELECT_CYCLE_HEAD_CHIP = 2
AP_SELECT_CYCLE_BODY_CHIP = 3
AP_SELECT_CYCLE_FOOT_CHIP = 4
AP_SELECT_USE_SUBTANK = 5
AP_ELVES_VANILLA = 0
AP_ELVES_NO_PENALTY = 1
AP_ELVES_AUTO = 2
AP_AIR_SPIN_HOLD_UP = 0
AP_AIR_SPIN_JUMP_SLASH = 1
AP_AIR_SPIN_DOUBLE_TAP = 2
AP_LOC_EXLIFE_FIRST = 231
AP_EXLIFE_COUNT = 10
AP_LOC_ITEMSANITY_FIRST = 301
AP_ITEMSANITY_COUNT = 82
AP_LOC_IMPORT_FIRST = 400
AP_IMPORT_ELF_COUNT = 28
AP_ITEM_IMPORT_ACCESS_FIRST = 320
AP_IMPORT_COUNT = 16
AP_SHOP_LOCATION_FIRST = 703
AP_SHOP_TEXT_COLS = 12
AP_SHOP_NAME_LINES = 3
AP_SHOP_PLAYER_LINES = 2
AP_SHOP_TEXT_END = 255
AP_SHOP_KIND_PLAIN = 0
AP_SHOP_KIND_PROGRESSION = 1
AP_SHOP_KIND_TRAP = 2
AP_SHOP_OWN_WORLD = 4
AP_SHOP_SLOTS_MAX = 90
AP_ITEM_STORY_MID = 229
AP_ITEM_STORY_LATE = 230
AP_ITEM_WEAPON_LEVEL_FIRST = 400
AP_ITEM_CODES_PER_WEAPON = 8
RANK_F = 0
RANK_E = 1
RANK_D = 2
RANK_C = 3
RANK_B = 4
RANK_A = 5
RANK_S = 6
AP_SLOT_OWN = 255
AP_LOC_FORM_FIRST = 383
AP_LOC_IMPORT_MINIBOSS_FIRST = 656
AP_IMPORT_MINIBOSS_COUNT = 18
AP_LOC_IMPORT_EXLIFE_FIRST = 674
AP_IMPORT_EXLIFE_COUNT = 21
AP_LOC_IMPORT_SUBTANK_FIRST = 695
AP_LOC_IMPORT_REFIGHT_FIRST = 697

# gAp
GAP = 0x0003EE80
READY = 0x0003EE80
VERSION = 0x0003EE84
ITEM_INBOX = 0x0003EE86
ITEM_INBOX_COUNT = 16
ITEM_INBOX_ELEMENT_SIZE = 2
ITEMS_APPLIED = 0x0003EEA6
INBOX_WRITE_INDEX = 0x0003EEA8
INBOX_READ_INDEX = 0x0003EEA9
CHECKED_LOCATIONS = 0x0003EEAA
CHECKED_LOCATIONS_COUNT = 100
SERVER_CHECKED = 0x0003EF0E
SERVER_CHECKED_COUNT = 100
RANK_ELF_USED = 0x0003EF72
DISKS_OWNED = 0x0003EF74
DEATH_COUNT = 0x0003EF76
KILL_REQUEST = 0x0003EF78
CAN_ACCEPT_ITEMS = 0x0003EF79
SHOP_HINTED = 0x0003EF7A
SHOP_HINTED_COUNT = 12

# gStageRun.id: Current stage
STAGE_ID = 0x000301A0

# gSpawnManager.area: Individual area of the stage
STAGE_AREA = 0x000300E1

# gApShopPrices
SHOP_PRICES_ROM_OFFSET = 0x00103200
SHOP_PRICES_COUNT = 90
SHOP_PRICES_ELEMENT_SIZE = 2

# gApShopItems
SHOP_ITEMS_ROM_OFFSET = 0x001032B4
SHOP_ITEMS_COUNT = 90
SHOP_ITEMS_SIZE = 68

# gApTally
TALLY_ROM_OFFSET = 0x001080A0
TALLY_COUNT = 793

# The game's text encoding, for names the shop prints
CHARMAP = {
    ' ': 0x00,
    '!': 0xCA,
    '"': 0xE9,
    '#': 0xCC,
    '$': 0xFF,
    '%': 0xCE,
    '&': 0xCF,
    "'": 0xD0,
    '(': 0xD1,
    ')': 0xD2,
    '*': 0xD3,
    '+': 0xD4,
    ',': 0xE8,
    '-': 0xD6,
    '.': 0xE5,
    '/': 0xD8,
    '0': 0x01,
    '1': 0x02,
    '2': 0x03,
    '3': 0x04,
    '4': 0x05,
    '5': 0x06,
    '6': 0x07,
    '7': 0x08,
    '8': 0x09,
    '9': 0x0A,
    ':': 0xD9,
    '=': 0xDB,
    '?': 0xDD,
    'A': 0x0B,
    'B': 0x0C,
    'C': 0x0D,
    'D': 0x0E,
    'E': 0x0F,
    'F': 0x10,
    'G': 0x11,
    'H': 0x12,
    'I': 0x13,
    'J': 0x14,
    'K': 0x15,
    'L': 0x16,
    'M': 0x17,
    'N': 0x18,
    'O': 0x19,
    'P': 0x1A,
    'Q': 0x1B,
    'R': 0x1C,
    'S': 0x1D,
    'T': 0x1E,
    'U': 0x1F,
    'V': 0x20,
    'W': 0x21,
    'X': 0x22,
    'Y': 0x23,
    'Z': 0x24,
    '[': 0xDE,
    ']': 0xDF,
    '_': 0xE0,
    'a': 0x25,
    'b': 0x26,
    'c': 0x27,
    'd': 0x28,
    'e': 0x29,
    'f': 0x2A,
    'g': 0x2B,
    'h': 0x2C,
    'i': 0x2D,
    'j': 0x2E,
    'k': 0x2F,
    'l': 0x30,
    'm': 0x31,
    'n': 0x32,
    'o': 0x33,
    'p': 0x34,
    'q': 0x35,
    'r': 0x36,
    's': 0x37,
    't': 0x38,
    'u': 0x39,
    'v': 0x3A,
    'w': 0x3B,
    'x': 0x3C,
    'y': 0x3D,
    'z': 0x3E,
}

# gApSeedConfig, ROM data
SEED_CONFIG_ROM_OFFSET = 0x00100624
SEED_CONFIG_SIZE = 36
SEED_CONFIG_FIELDS = {   # ap.h name: (offset, size)
    "requiredDisks": (0, 2),
    "startingWeapons": (2, 1),
    "exSkillRank": (3, 1),
    "itemsanity": (4, 1),
    "exLifeSanity": (5, 1),
    "selectButton": (6, 1),
    "damageUpgrades": (7, 1),
    "cyberElves": (8, 1),
    "diskNamePopup": (9, 1),
    "infiniteLives": (10, 1),
    "finalStageRank": (11, 1),
    "enemyDiskMarkers": (12, 1),
    "legacyStages": (13, 1),
    "attackMode": (14, 1),
    "randomEnemies": (15, 1),
    "doubleTapDash": (16, 1),
    "airSpinSlash": (17, 1),
    "slotImport": (18, 15),
    "requiredStages": (33, 1),
    "totalChecks": (34, 2),
}

# Stage id: the ROM offset and byte size of each BG palette
STAGE_PALETTES = {
    1: [(0xDAC57C, 96), (0xDAF0DC, 128), (0xDB2B9C, 192), (0xDB571C, 192), (0xDB78B0, 128)],
    2: [(0xDC9B80, 192), (0xDCD840, 192), (0xDD12C0, 192), (0xDD5300, 224), (0xDD730C, 192), (0xDD92A0, 192), (0xDDA864, 96)],
    3: [(0xDDD800, 192), (0xDDF820, 224), (0xDE20BC, 224), (0xDE3BA4, 160)],
    4: [(0xDEB7B0, 224), (0xDEF790, 128), (0xDF2E50, 32), (0xDF6E70, 192), (0xDFAF30, 224)],
    5: [(0xDFDEC0, 160), (0xE007D4, 192), (0xE03510, 160), (0xE05AC4, 96)],
    6: [(0xE07824, 192), (0xE095D0, 192), (0xE0AD28, 64), (0xE0C398, 224), (0xE0DA7C, 224), (0xE10670, 192), (0xE119A4, 224)],
    7: [(0xE14008, 224), (0xE17DE8, 224), (0xE18D08, 32), (0xE197C0, 32)],
    8: [(0xE1C14C, 224), (0xE1F47C, 192), (0xE20F4C, 224), (0xE22D88, 224)],
    9: [(0xE24534, 224), (0xE273C4, 224), (0xE29988, 224), (0xE2B53C, 224), (0xE2D874, 192)],
    10: [(0xE2FC58, 192), (0xE319F8, 224), (0xE33BE0, 160), (0xE35794, 96)],
    11: [(0xE39858, 224), (0xE3CDB8, 224), (0xE404D8, 192), (0xE43058, 128), (0xE470D8, 224)],
    12: [(0xDAC57C, 96), (0xDBB8F0, 96), (0xDBF1D0, 64), (0xDC2E10, 160), (0xDC5AB4, 64)],
    13: [(0xDDF820, 224), (0xDE5760, 224), (0xDE7178, 224), (0xDE8EE0, 224)],
    14: [(0xE49680, 160), (0xE4B980, 96), (0xE4E490, 96), (0xE5083C, 96), (0xE53510, 96)],
    15: [(0xE557F4, 224), (0xE57A90, 160), (0xE59200, 128), (0xE5B9C8, 224)],
    16: [(0xE5DC58, 224), (0xE608D0, 192), (0xE618CC, 160), (0xE64188, 224), (0xE67D74, 192), (0xE6B1DC, 224)],
    17: [(0xE6CB38, 224), (0xE6E704, 224), (0xE727E4, 224), (0xE768C4, 224), (0xE78984, 224), (0xE79D18, 160)],
}
