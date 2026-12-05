"""Look up a drawing by the same public definition shown on the review card."""

from functools import lru_cache
import json
from pathlib import Path
import re
import unicodedata

from wordbank_v2 import normalize_english_key


ASSET_DIR = Path(__file__).resolve().parent / 'static' / 'word-illustrations'
ASSET_URL = '/static/word-illustrations/'
IMAGE_NAME = re.compile(r'[0-9a-f]{24}\.webp\Z')


def meaning_key(meaning):
    text = unicodedata.normalize('NFKC', str(meaning or '')).casefold()
    return ' '.join(text.split())


@lru_cache(maxsize=1)
def _read_index(path, _version):
    data = json.loads(path.read_text(encoding='utf-8'))
    return data if isinstance(data, dict) else {}


def _index():
    path = ASSET_DIR / 'catalog.json'
    try:
        stat = path.stat()
        return _read_index(path, (stat.st_ino, stat.st_size, stat.st_mtime_ns))
    except (OSError, ValueError):
        return {}


def find_word_image(english, meaning):
    entries = _index().get(normalize_english_key(english))
    row = entries.get(meaning_key(meaning)) if isinstance(entries, dict) else None
    if not isinstance(row, dict):
        return None
    name, alt = row.get('file'), row.get('alt')
    if not isinstance(name, str) or not IMAGE_NAME.fullmatch(name) or not isinstance(alt, str) or not alt.strip():
        return None
    return {'src': ASSET_URL + name, 'alt': alt}
