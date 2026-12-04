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
    Items are listed without headings, sorted by category (config.ITEM_CATEGORIES order), then
    main-currency items before premium ones, each cheapest first. Long shops continue in the next message.
    """
    currency_order = list(config.CURRENCIES)
    category_order = {c: i for i, c in enumerate(config.ITEM_CATEGORIES)}
    entries = []  # (category rank, currency rank, original position, line)
    for position, (name, price, _description, currency_type, category) in enumerate(items):
        key = currency_type if currency_type in config.CURRENCIES else 'main'
        entries.append((category_order.get(config.item_category(category), len(category_order)),
                        currency_order.index(key), position, f"{INDENT}﹒**{name}**　{_price(key, price)}"))
    lines = [entry[3] for entry in sorted(entries)]

    intro = (shop.get('intro') or '').strip()
    parts, current, chunk, size = [], ([intro] if intro else []), [], len(intro)
    for line in lines:
        if chunk and size + len(line) > PART_LIMIT:
            current.append(f"\n{BLANK}\n".join(chunk))
            parts.append(current)
            current, chunk, size = [], [], 0
        chunk.append(line)
        size += len(line) + 4
    if chunk:
        current.append(f"\n{BLANK}\n".join(chunk))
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
