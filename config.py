"""
Central configuration for the bot AND the dashboard.

Everything that is specific to this server (names, emojis, currencies,
minigames, rewards, ports, admins) lives here, so changing the theme never
requires touching the command or database code.

Values marked "env" can be overridden in the .env file without editing code.
"""
import os

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'))

# ==================== GENERAL ====================

BOT_NAME = "Identity V Bot"          # Shown in the dashboard header / login page
DB_FILE = os.getenv("DB_FILE", "game_database.db")  # env

# Discord server the dashboard creates reservations for. env: GUILD_ID
GUILD_ID = os.getenv("GUILD_ID", "0")

# Users who can edit ANY character and use admin commands.
# Review this list for the new server!
ADMIN_IDS = [
    790588177240555561,
    1416546676189167796,  # Pao
]

# ==================== PORTS & SERVICES ====================
# The old bot uses 5000/5002 on the same Pi, so this one uses 5010/5012.

BOT_API_HOST = "127.0.0.1"  # Internal API: only reachable from this machine
BOT_API_PORT = int(os.getenv("BOT_API_PORT", "5012"))        # env
DASHBOARD_PORT = int(os.getenv("DASHBOARD_PORT", "5010"))    # env
BOT_API_URL = f"http://127.0.0.1:{BOT_API_PORT}"

# systemd service names restarted by the dashboard's "Pull Updates" button
BOT_SERVICE = os.getenv("BOT_SERVICE", "idvbot")                    # env
DASHBOARD_SERVICE = os.getenv("DASHBOARD_SERVICE", "idvdashboard")  # env

# ==================== CURRENCIES ====================
# The keys "main" and "premium" are fixed (they are used in the database).
# Only change the names and emojis here.

CURRENCIES = {
    "main": {
        "name": "Clues",
        "emoji": "<:clues:1574857663613903061>",
    },
    "premium": {
        "name": "Echoes",   
        "emoji": "<:echoes:1574854253816582257>",
    },
}

# Database column for each currency (do not change after the database exists)
CURRENCY_COLUMNS = {"main": "currency_main", "premium": "currency_premium"}

# Exchange rates for /exchange (deliberately asymmetric, like the old bot)
MAIN_TO_PREMIUM_RATE = 20000   # 20,000 main -> 1 premium
PREMIUM_TO_MAIN_RATE = 5000    # 1 premium  -> 5,000 main

# ==================== ROLES & MATCHES ====================

ROLES = ["Hunter", "Survivor"]

# /match: performance 0-4 -> (main reward, premium reward)
MATCH_REWARDS = {
    0: (0, 0),
    1: (3000, 0),
    2: (6000, 0),
    3: (9000, 1),
    4: (12000, 2),
}

# Result line shown in the /match embed
MATCH_RESULT_TEXT = {
    "Hunter": {
        0: "0 Eliminations (Defeat)",
        1: "1 Elimination",
        2: "2 Eliminations (Draw)",
        3: "3 Eliminations",
        4: "4 Eliminations (Perfect Victory)",
    },
    "Survivor": {
        0: "0 Survivors Escaped (Defeat)",
        1: "1 Survivor Escaped",
        2: "2 Survivors Escaped (Draw)",
        3: "3 Survivors Escaped",
        4: "4 Survivors Escaped (Perfect Escape!)",
    },
}

# /matchreward: reward per escape/elimination -> (main, premium)
MATCH_REWARD_PER_COUNT = (5000, 1)

# /boostreward (admin): package for boosting the server -> (main, premium)
BOOST_REWARD = (25000, 15)

# ==================== STICKY MESSAGES ====================

# Seconds of quiet in a channel before its sticky is moved back to the bottom
# (so a busy chat moves it once instead of after every message)
STICKY_DELAY_SECONDS = 5

# ==================== CLOCKS (voice channel names) ====================

# Name of a clock channel. {clock} = clock face for that hour, {label} = name set on the dashboard,
# {time} = the local time
CLOCK_FORMAT = "{clock} {label} · {time}"
CLOCK_TIME_FORMAT = "%I:%M %p"     # 12-hour "2:30 PM"; use "%H:%M" for 24-hour "14:30"
# Discord allows only 2 renames per channel every 10 minutes, so the time moves in steps of 10
CLOCK_STEP_MINUTES = 10

# Places to choose from on the dashboard: label -> time zone (summer time is handled automatically)
CLOCK_TIMEZONES = {
    "US West (Los Angeles)": "America/Los_Angeles",
    "US Mountain (Denver)": "America/Denver",
    "US Central (Chicago)": "America/Chicago",
    "US East (New York)": "America/New_York",
    "Chile (Santiago)": "America/Santiago",
    "Brazil (São Paulo)": "America/Sao_Paulo",
    "UK (London/Glasgow)": "Europe/London",
    "Europe (Berlin/Paris)": "Europe/Berlin",
    "Eastern Europe (Helsinki)": "Europe/Helsinki",
    "Russia (Moscow)": "Europe/Moscow",
    "India (Kolkata)": "Asia/Kolkata",
    "Southeast Asia (Bangkok)": "Asia/Bangkok",
    "China / Philippines (Shanghai)": "Asia/Shanghai",
    "Japan / Korea (Tokyo)": "Asia/Tokyo",
    "Australia East (Sydney)": "Australia/Sydney",
    "New Zealand (Auckland)": "Pacific/Auckland",
}

# ==================== RESERVATIONS & ROSTER ====================

def _id_list(value):
    return [int(x) for x in (value or "").split(",") if x.strip().isdigit()]


RESERVE_CHANNEL_ID = int(os.getenv("RESERVE_CHANNEL_ID", "1574169279601967184"))  # members use /reserve here
STAFF_CHANNEL_ID = int(os.getenv("STAFF_CHANNEL_ID", "1574176734520156241"))      # requests & leave alerts
# Old single roster post (before Hunters and Survivors got their own posts). Only used to clean
# up the old roster messages once; the per-role post IDs are set on the dashboard Roster page.
ROSTER_CHANNEL_ID = int(os.getenv("ROSTER_CHANNEL_ID", "0") or 0)

# Besides ADMIN_IDS, members with one of these roles can approve/deny requests. env: STAFF_ROLE_IDS=id,id
STAFF_ROLE_IDS = _id_list(os.getenv("STAFF_ROLE_IDS"))

RESERVATION_DAYS = 14               # length of a normal approval
MAX_RESERVATION_DAYS = 14           # longest length staff can choose
MAX_RESERVATIONS_PER_MEMBER = 2     # active reservations + requests waiting for staff
RESERVATION_REMINDER_HOURS = 24     # "ends soon" ping with the Extend button

# Starting layout of the roster. Everything here can be changed on the dashboard
# (Roster -> Layout); these values are only used until something is saved there.
ROSTER_DEFAULTS = {
    "style": "embed",                              # "embed" or "message" (plain text)
    "line_format": "﹕﹒{character} ― {player}",    # {character}, {name}, {title}, {player}
    "reserved_suffix": " (reserved)",
    "alternate_indent": "1",                       # indent every second line
    "blank_lines": "1",                            # empty line between characters
    "empty_text": "*No characters yet.*",
}
for _role in ROLES:
    ROSTER_DEFAULTS.update({
        # Forum post of this role's roster; set on the dashboard (or env: ROSTER_HUNTER_CHANNEL_ID, ...)
        f"{_role}_channel_id": os.getenv(f"ROSTER_{_role.upper()}_CHANNEL_ID", ""),
        f"{_role}_title": f"{_role}s",
        f"{_role}_color": "#000000",
        f"{_role}_intro": "",
        f"{_role}_footer": "",
        f"{_role}_thumbnail": "",
        f"{_role}_image": "",
    })

# ==================== CRYPTIC NOTES (/cnmatch) ====================
# Maps are created on first start; their anomalies, classics (each with its own sell value)
# and texts are managed on the dashboard (Match Messages -> Cryptic Notes).

# Chance (%) of dying from other causes (quota not met, a fall, ...), per map
CN_MAPS = {
    "A Bringer of Doom": 8,
    "Phosphorescence Disease": 12,   # slightly more difficult
}
# What {map} becomes in the result texts ("in the manor"). Only the starting value: it's changed
# on the dashboard (Cryptic Notes -> Maps). The map's real name is still used everywhere else.
CN_MAP_PLACES = {
    "A Bringer of Doom": "the manor",
    "Phosphorescence Disease": "the mines",
}

# Classic tiers, from cheapest/most common to most expensive/rarest.
# weight = how often the tier is picked (out of the total of all four; EX 0.5 = about 1 in 35 surviving
# runs finds at least one Exquisite, 4 was about 1 in 5). value = only a suggestion, pre-filled when an
# imported line has no price; every classic's real sell value is set on the dashboard.
CN_TIERS = {
    "B":  {"label": "B-Tier Classic",    "weight": 55, "value": 150,  "emoji": "<:btier:1575497460078608384>"},
    "A":  {"label": "A-Tier Classic",    "weight": 28, "value": 400,  "emoji": "<:atier:1575497461810724894>"},
    "S":  {"label": "S-Tier Classic",    "weight": 13, "value": 1000, "emoji": "<:stier:1575497458274930708>"},
    "EX": {"label": "Exquisite Classic", "weight": 0.5, "value": 3000, "emoji": "<:exquisite:1575497456408596610>"},
}

# Chance (%) that an anomaly kills you, by its danger level (1 = weak, 5 = deadliest).
# With several anomalies, each one rolls on its own; the first that hits is the killer.
CN_DANGER_KILL_CHANCE = {1: 3, 2: 6, 3: 10, 4: 15, 5: 22}

# How many anomalies appear in one match: {count: weight}. The whole group meets the same ones.
# (Never more than the map has.)
CN_ANOMALY_COUNT_WEIGHTS = {1: 50, 2: 35, 3: 15}

# How many classics a surviving character finds (1-9): weights, 5-6 most common
CN_ITEM_COUNT_WEIGHTS = {1: 2, 2: 4, 3: 7, 4: 12, 5: 20, 6: 20, 7: 15, 8: 11, 9: 9}

# Clues for surviving, by result, on top of the classics (0 = no survival bonus; the line is hidden then)
CN_REWARDS = {"barely": 0, "normal": 0, "great": 0}

# Exhaustion: from the 3rd run within an hour the player is warned;
# from the 4th run on, the chance of dying from other causes goes up by this many %
CN_EXHAUSTION_RUNS = 3
CN_EXHAUSTION_WINDOW = 3600
CN_EXHAUSTED_EXTRA_DEATH = 20

# After dying, a character can't enter Cryptic Notes again for this many hours (0 = no cooldown)
CN_DEATH_COOLDOWN_HOURS = 12

# Groups: up to this many characters; invites expire after this many seconds
CN_GROUP_MAX = 4
CN_INVITE_TIMEOUT = 600

# Result types (texts for each are written on the dashboard)
CN_OUTCOMES = {
    "barely": "Barely made quota (1-3 items)",
    "normal": "Made quota",
    "great": "Big haul (7+ items or 2+ S-Tier/Exquisite)",
    "death_anomaly": "Killed by an anomaly",
    "death_other": "Died another way (quota not met, fall, ...)",
}
# Extra small line under every death ("" = none; write it into the result texts yourself instead)
CN_RESPAWN_TEXT = ""

# Cryptic Notes emojis: replace any value with a custom emoji, e.g. "<:skull:123456789012345678>"
# (the tier emojis are in CN_TIERS above)
CN_EMOJI = "<a:book_pages:1575444097081286716>"                      # title of every /cnmatch message
CN_ICONS = {
    "survived": "<:6yes:1575234590149447790>",               # group result: character made it out
    "died": "<:dead:1575494719083909120>",                    # character died
    "exhausted": "<a:warning:1575442604840194128>",               # exhaustion warning
    "danger_full": "▰",             # danger bar: filled part ...
    "danger_empty": "▱",            # ... and empty part (5 symbols in total)
    "leader": "<:leader:1575454587152896083>",                 # group invite: leader
    "accepted": "<:6yes:1575234590149447790>",               # group invite: accepted
    "declined": "<:no:1575234605059932301>",               # group invite: declined
    "pending": "<a:268692hourglassnotdone:1575448925261922314>",                # group invite: no answer yet
}

# ==================== MINIGAMES ====================
# Each entry becomes a slash command, a dashboard page and a loot table.
# To add a minigame later, add an entry here and restart; the database
# table and level columns are created automatically.

MINIGAMES = {
    "scavenging": {
        "label": "Scavenging",
        "command_description": "Go scavenging for useful items!",
        "emoji": "<:scavenging:1575490142141939743>",
        "dashboard_icon": "bi-search",
        "found_field": "Found",
        "attempt_button": "Retrieve Item",
        "leave_button": "Leave It",
        "success_title": "Successful Retrieval!",
        "success_text": "Successfully retrieved **{item}**!",
        "fail_title": "Failed Retrieval!",
        "leave_title": "Item Left Behind",
        "leave_text": "**{name}** decided to leave the **{item}** behind.",
        "default_flee": "You decided to leave the {item} where it was.",
        "default_fail": "The **{item}** was too damaged or out of reach to retrieve.",
    },
    "foraging": {
        "label": "Foraging",
        "command_description": "Go foraging for plants and natural resources!",
        "emoji": "<:foraging:1575490140552568884>",
        "dashboard_icon": "bi-flower1",
        "found_field": "Spotted",
        "attempt_button": "Gather",
        "leave_button": "Leave It",
        "success_title": "Successful Harvest!",
        "success_text": "Successfully gathered **{item}**!",
        "fail_title": "Failed Harvest!",
        "leave_title": "Left Untouched",
        "leave_text": "**{name}** decided to leave the **{item}** untouched.",
        "default_flee": "You decided to leave the {item} where it grows.",
        "default_fail": "The **{item}** crumbled in your hands before you could gather it.",
    },
}

# XP: success = base + difficulty * per_difficulty, fail = success // 4
MINIGAME_XP_BASE = 10
MINIGAME_XP_PER_DIFFICULTY = 5
MINIGAME_XP_LEAVE = 5

# ==================== INVENTORY ====================

# Sections of the shop posts and of the /profile inventory, in this order.
# Items with a category that isn't listed here (e.g. older ones) count as Miscellaneous.
ITEM_CATEGORIES = ['Tools', 'Clothes', 'Supplies', 'Utilities', 'Room Upgrades', 'Miscellaneous']
FALLBACK_CATEGORY = 'Miscellaneous'
INVENTORY_ITEMS_PER_PAGE = 15       # /profile inventory: items per page before ◀ ▶ buttons appear

# ==================== LOOK & FEEL ====================
# Emojis: Unicode defaults work everywhere. To use your server's custom emojis,
# replace a value with the full emoji code, e.g. "<:clue:123456789012345678>"
# (type \:emoji_name: in Discord to get it; animated ones start with <a:).

EMOJI = {
    "success": "<:6yes:1575234590149447790>",
    "error": "<:no:1575234605059932301>",
    "profile": "<:home:1575499316120789062>",
    "inventory": "<:inv:1575499317668479158>",
    "match": "<:match:1575494717460844544>",
    "dice": "<a:dice:1575495465435271220>",
    "choose": "<:misc:1575496423128965250>",
    "location": "<:misc:1575496423128965250>",
    "level_up": "<:lvlup:1575498795511455784>",
    "boost": "<:boost:1576853903729758228>",
    "shop": "<:inv:1575499317668479158>",
    "Hunter": "<:misc:1575496423128965250>",
    "Survivor": "<:misc:1575496423128965250>",
}

# Between the emoji and the text in every embed title: "⭐  .  Norton"
TITLE_SEP = "  .  "
# Label above lists in bot messages ("˖ Rewards"). {name} is replaced by the label.
SECTION_STYLE = "˖ {name}"

COLOR_DEFAULT = (0, 0, 0)       # Normal embeds
COLOR_ERROR = (0, 0, 0)         # Errors / failures

# Bot status, rotated every few hours
STATUS_ROTATION_HOURS = 3
STATUS_MESSAGES = [
    ("watching", "/help | Watching the matches unfold"),
    ("watching", "/help | Watching survivors decode ciphers"),
    ("playing", "/help | Playing with the survivors' hope"),
    ("watching", "/help | Watching the manor's secrets unravel"),
    ("playing", "/help | Playing an endless game of chase"),
]


def item_category(category):
    """The ITEM_CATEGORIES entry matching this category (any case), else FALLBACK_CATEGORY."""
    cleaned = (category or "").strip().lower()
    return next((c for c in ITEM_CATEGORIES if c.lower() == cleaned), FALLBACK_CATEGORY)


def currency_label(key):
    """'🔍 Clues' style label for a currency key."""
    c = CURRENCIES[key]
    return f"{c['emoji']} {c['name']}"
