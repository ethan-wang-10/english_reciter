"""Validate and install a complete snapshot of the published illustration index."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile


FILENAME = re.compile(r'[0-9a-f]{24}\.webp\Z')


def read_index(path):
    index = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(index, dict) or not index:
        raise ValueError(f'Empty or malformed illustration index: {path}')
    for term, senses in index.items():
        if not isinstance(term, str) or not term.strip() or not isinstance(senses, dict) or not senses:
            raise ValueError(f'Invalid term: {term!r}')
        for sense, drawing in senses.items():
            if (not isinstance(sense, str) or not sense.strip() or not isinstance(drawing, dict)
                    or not isinstance(drawing.get('file'), str) or not FILENAME.fullmatch(drawing['file'])
                    or not isinstance(drawing.get('alt'), str) or not drawing['alt'].strip()):
                raise ValueError(f'Invalid illustration entry: {term!r} / {sense!r}')
    return index


def check_image(path):
    content = path.read_bytes()
    if (content[:4] != b'RIFF' or content[8:12] != b'WEBP'
            or hashlib.sha256(content).hexdigest()[:24] + '.webp' != path.name):
        raise ValueError(f'Invalid content-addressed WebP: {path}')
    return content


def atomic_write(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
        try:
            temp.write(content)
            temp.flush()
            os.fchmod(temp.fileno(), 0o644)
            os.fsync(temp.fileno())
            os.replace(staged, path)
        finally:
            staged.unlink(missing_ok=True)


def publish(source, destination):
    index = read_index(source / 'catalog.json')
    names = {row['file'] for senses in index.values() for row in senses.values()}
    current_path = destination / 'catalog.json'
    if current_path.exists():
        current = read_index(current_path)
        for name, senses in current.items():
            if not senses.keys() <= index.get(name, {}).keys():
                raise ValueError(f'Batch would remove a published sense of {name!r}')
    incoming = []
    for name in sorted(names):
        live = destination / name
        if (source / name).is_file():
            content = check_image(source / name)
            if not live.exists():
                incoming.append((live, content))
            elif check_image(live) != content:
                raise ValueError(f'Two different files share the same name: {name}')
        else:
            check_image(live)

    destination.mkdir(parents=True, exist_ok=True)
    destination.chmod(0o755)
    for path, content in incoming:
        atomic_write(path, content)
    atomic_write(current_path, (source / 'catalog.json').read_bytes())
    return {'words': len(index), 'senses': sum(map(len, index.values())),
            'images': len(names), 'new_images': len(incoming)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    print(json.dumps(publish(args.source, args.destination)))


if __name__ == '__main__':
    main()
