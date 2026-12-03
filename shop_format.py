"""How a shop looks in Discord. Used by the bot (posting) and the dashboard (preview), so both match."""
import config

BLANK = "⠀"            # Discord keeps a line holding this invisible character
INDENT = "⠀⠀"
PART_LIMIT = 3500      # characters per shop message (Discord allows 4096 per embed)


def _body(blocks):
    blocks = [b.strip("\n") for b in blocks if b and b.strip()]
    return f"{BLANK}\n" + f"\n{BLANK}\n".join(blocks) + f"\n{BLANK}" if blocks else ""


def _price(currency_key, amount):
    c = config.CURRENCIES[currency_key]
    return f"{c['emoji']} {amount:,} {c['name']}"


def _heading(label):
    return f"**{config.SECTION_STYLE.format(name=label)}**"


def parse_color(value):
    """'#1a2b3c' / '1a2b3c' -> int, black if empty or invalid."""
    value = (value or "").strip().lstrip("#")
    try:
        return int(value, 16) if len(value) == 6 else 0
    except ValueError:
        return 0


def build_shop_parts(shop, items):
    """One dict per Discord message: title, description, footer, color, image, thumbnail.

    shop: dict with name, intro, color, image_url, thumbnail_url.
    items: [(item_name, price, description, currency_type, category)], cheapest first.
    Items are grouped by category (config.ITEM_CATEGORIES order) with an empty line between the groups;
    inside a group main-currency items come first, each currency cheapest first.
    Long shops continue in the next message.
    """
    currency_order = list(config.CURRENCIES)
    groups = {}  # category -> [(currency key, price, name)]
    for name, price, _description, currency_type, category in items:
        key = currency_type if currency_type in config.CURRENCIES else 'main'
        groups.setdefault(config.item_category(category), []).append((key, price, name))
    sections = []  # (category, [item lines])
    for category in sorted(groups, key=lambda c: config.ITEM_CATEGORIES.index(c)
                           if c in config.ITEM_CATEGORIES else len(config.ITEM_CATEGORIES)):
        entries = sorted(groups[category], key=lambda e: currency_order.index(e[0]))  # stable: keeps price order
        sections.append((category, [f"{INDENT}﹒{name}　{_price(key, price)}" for key, price, name in entries]))

    intro = (shop.get('intro') or '').strip()
    parts, current, size = [], ([intro] if intro else []), len(intro)
    for label, lines in sections:
        chunk = []
        for line in lines:
            if chunk and size + len(line) > PART_LIMIT:
                current.append(_heading(label) + f"\n{BLANK}\n" + f"\n{BLANK}\n".join(chunk))
                parts.append(current)
                current, chunk, size = [], [], 0
            chunk.append(line)
            size += len(line) + 4
        current.append(_heading(label) + f"\n{BLANK}\n" + f"\n{BLANK}\n".join(chunk))
        size += len(label) + 10
    if not items:
        current.append("The shop is empty right now.")
    parts.append(current)

    emoji = config.EMOJI.get('shop', '🛒')
    result = []
    for index, blocks in enumerate(parts):
        result.append({
            'title': f"{emoji}{config.TITLE_SEP}{shop.get('name') or 'Shop'}" if index == 0 else None,
            'description': _body(blocks),
            'footer': None,
            'color': shop.get('color') or '000000',
            'thumbnail': shop.get('thumbnail_url') if index == 0 else None,
            'image': None,
        })
    result[-1]['footer'] = "Buy with /buy"
    result[-1]['image'] = shop.get('image_url')  # the big image goes at the very end
    return result
