"""Clock channels: the voice channel name that shows a place's local time.

Used by the bot (renaming the channels) and the dashboard (preview).
"""
import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import config


def clock_channel_name(label, timezone, now=None):
    """'🕝 Europe · 14:30', rounded down to CLOCK_STEP_MINUTES. None if the time zone is unknown."""
    try:
        local = (now or datetime.datetime.now(datetime.timezone.utc)).astimezone(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        return None
    local = local.replace(minute=local.minute - local.minute % config.CLOCK_STEP_MINUTES, second=0, microsecond=0)
    hour12 = local.hour % 12 or 12
    # 🕐-🕛 are U+1F550..U+1F55B (full hours), 🕜-🕧 U+1F55C..U+1F567 (half past)
    face = chr((0x1F55C if local.minute >= 30 else 0x1F550) + hour12 - 1)
    time = local.strftime(config.CLOCK_TIME_FORMAT)
    if config.CLOCK_TIME_FORMAT.startswith("%I"):
        time = time.lstrip("0")  # "2:30 PM" instead of "02:30 PM"
    return config.CLOCK_FORMAT.format(clock=face, label=label, time=time)[:100]
