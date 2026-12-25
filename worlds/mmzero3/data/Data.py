# Fields to be read from gAp and gApSeedConfig.
# EWRAM address minus 0x02000000

# gAp.ready reads AP_READY once the game has booted, and gAp.version reads AP_VERSION.
AP_READY = 0x335A5041      # Spells out 'APZ3' in little endian
AP_VERSION = 27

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
AP_MAX_LOCATION_ID = 944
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
AP_ZERO_COLOR_BODY_CHIP = 0
AP_ZERO_COLOR_FORM = 1
AP_ZERO_COLOR_FIXED = 2
AP_LOC_EXLIFE_FIRST = 231
AP_EXLIFE_COUNT = 10
AP_LOC_ITEMSANITY_FIRST = 301
AP_ITEMSANITY_COUNT = 82
AP_LOC_IMPORT_FIRST = 400
AP_IMPORT_ELF_COUNT = 28
AP_ITEM_IMPORT_ACCESS_FIRST = 320
AP_IMPORT_COUNT = 16
AP_SHOP_LOCATION_FIRST = 704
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
AP_IMPORT_EXLIFE_COUNT = 22
AP_LOC_IMPORT_SUBTANK_FIRST = 696
AP_LOC_IMPORT_REFIGHT_FIRST = 698
AP_LOC_IMPORT_ITEMSANITY_FIRST = 794
AP_IMPORT_ITEMSANITY_COUNT = 151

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
CHECKED_LOCATIONS_COUNT = 119
SERVER_CHECKED = 0x0003EF21
SERVER_CHECKED_COUNT = 119
RANK_ELF_USED = 0x0003EF98
DISKS_OWNED = 0x0003EF9A
DEATH_COUNT = 0x0003EF9C
KILL_REQUEST = 0x0003EF9E
CAN_ACCEPT_ITEMS = 0x0003EF9F
SHOP_HINTED = 0x0003EFA0
SHOP_HINTED_COUNT = 12

# gStageRun.id: Current stage
STAGE_ID = 0x000301A0

# gSpawnManager.area: Individual area of the stage
STAGE_AREA = 0x000300E1

# gApShopPrices
SHOP_PRICES_ROM_OFFSET = 0x00103D28
SHOP_PRICES_COUNT = 90
SHOP_PRICES_ELEMENT_SIZE = 2

# gApShopItems
SHOP_ITEMS_ROM_OFFSET = 0x00103DDC
SHOP_ITEMS_COUNT = 90
SHOP_ITEMS_SIZE = 68

# gApTally
TALLY_ROM_OFFSET = 0x00108BCC
TALLY_COUNT = 945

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
SEED_CONFIG_ROM_OFFSET = 0x00101100
SEED_CONFIG_SIZE = 104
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
    "zeroColor": (18, 1),
    "zeroFixedColor": (19, 1),
    "hitBlood": (20, 1),
    "slotImport": (21, 15),
    "requiredStages": (36, 1),
    "totalChecks": (38, 2),
    "playerName": (40, 64),
}

# Stage id: the ROM offset and byte size of each BG palette
STAGE_PALETTES = {
    1: [(0xDAF800, 96), (0xDB2360, 128), (0xDB5E20, 192), (0xDB89A0, 192), (0xDBAB34, 128)],
    2: [(0xDCCE04, 192), (0xDD0AC4, 192), (0xDD4544, 192), (0xDD8584, 224), (0xDDA590, 192), (0xDDC524, 192), (0xDDDAE8, 96)],
    3: [(0xDE0A84, 192), (0xDE2AA4, 224), (0xDE5340, 224), (0xDE6E28, 160)],
    4: [(0xDEEA34, 224), (0xDF2A14, 128), (0xDF60D4, 32), (0xDFA0F4, 192), (0xDFE1B4, 224)],
    5: [(0xE01144, 160), (0xE03A58, 192), (0xE06794, 160), (0xE08D48, 96)],
    6: [(0xE0AAA8, 192), (0xE0C854, 192), (0xE0DFAC, 64), (0xE0F61C, 224), (0xE10D00, 224), (0xE138F4, 192), (0xE14C28, 224)],
    7: [(0xE1728C, 224), (0xE1B06C, 224), (0xE1BF8C, 32), (0xE1CA44, 32)],
    8: [(0xE1F3D0, 224), (0xE22700, 192), (0xE241D0, 224), (0xE2600C, 224)],
    9: [(0xE277B8, 224), (0xE2A648, 224), (0xE2CC0C, 224), (0xE2E7C0, 224), (0xE30AF8, 192)],
    10: [(0xE32EDC, 192), (0xE34C7C, 224), (0xE36E64, 160), (0xE38A18, 96)],
    11: [(0xE3CADC, 224), (0xE4003C, 224), (0xE4375C, 192), (0xE462DC, 128), (0xE4A35C, 224)],
    12: [(0xDAF800, 96), (0xDBEB74, 96), (0xDC2454, 64), (0xDC6094, 160), (0xDC8D38, 64)],
    13: [(0xDE2AA4, 224), (0xDE89E4, 224), (0xDEA3FC, 224), (0xDEC164, 224)],
    14: [(0xE4C904, 160), (0xE4EC04, 96), (0xE51714, 96), (0xE53AC0, 96), (0xE56794, 96)],
    15: [(0xE58A78, 224), (0xE5AD14, 160), (0xE5C484, 128), (0xE5EC4C, 224)],
    16: [(0xE60EDC, 224), (0xE63B54, 192), (0xE64B50, 160), (0xE6740C, 224), (0xE6AFF8, 192), (0xE6E460, 224)],
    17: [(0xE6FDBC, 224), (0xE71988, 224), (0xE75A68, 224), (0xE79B48, 224), (0xE7BC08, 224), (0xE7CF9C, 160)],
}
