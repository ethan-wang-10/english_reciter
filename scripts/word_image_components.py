"""Render curated vector components as original vocabulary scenes."""

import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from PIL import Image


SCENES = Path(__file__).resolve().parent / 'word_image_components.json'
SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
ALLOWED = {'svg', 'g', 'path', 'rect', 'circle', 'ellipse', 'polygon', 'polyline',
           'line', 'defs', 'clipPath', 'mask'}
PALETTES = {
    'object': ('#e8f0eb', '#d5e2d9', '#c0d5ca', '#243948', '#82b6b6', '#395d68', '#f3bd61'),
    'living': ('#f2ecdc', '#e0e5cf', '#cad7bf', '#243948', '#8eb48a', '#456c59', '#e9af64'),
    'people': ('#f7eedf', '#e8dac5', '#d8cbb8', '#243948', '#e6af8b', '#714f47', '#f3c277'),
    'journey': ('#e3eef0', '#cfdedb', '#bacfc9', '#243948', '#8dbbc9', '#406575', '#eec17e'),
    'food': ('#f7ecd9', '#eadbc2', '#dbcaad', '#243948', '#eab281', '#774e41', '#f5d689'),
    'motion': ('#eceee3', '#dce4d4', '#c5d5c1', '#243948', '#a2c0a7', '#3c7064', '#e3a776'),
    'study': ('#e7edf3', '#d6e2e6', '#c4d5db', '#243948', '#9db7cc', '#4b5d78', '#f0c77d'),
}
OBJECT_COLORS = {
    'bat': ('#9da6bc', '#45495f', '#bac2cb'),
    'crab': ('#df937e', '#9c524d', '#f2bc8d'),
    'deer': ('#c59979', '#796352', '#edd0a4'),
    'dolphin': ('#8ebccb', '#406575', '#b9d7d7'),
    'duck': ('#f2cc72', '#746346', '#e59d58'),
    'eagle': ('#ba977b', '#776353', '#eee4c6'),
    'eggplant': ('#b99bbf', '#65557c', '#84a882'),
    'garlic': ('#eee2c8', '#79735d', '#abc09c'),
    'honey': ('#f1ce78', '#8a6c4b', '#dfad56'),
    'lightning': ('#f2c360', '#7d6740', '#f4dea4'),
    'lotus': ('#dca0a8', '#8d586d', '#82ae8c'),
    'panda': ('#f7f0dd', '#35434a', '#acc4a7'),
    'peach': ('#e9ad91', '#885b57', '#85ab83'),
    'pig': ('#eeadad', '#795559', '#efc09d'),
    'pigeon': ('#a2aabd', '#626f80', '#d6dce0'),
    'red-envelope': ('#df8e7b', '#81564e', '#f3c778'),
    'rice': ('#eec792', '#78614b', '#fff5de'),
    'sandstorm': ('#d8b882', '#967452', '#ebcb92'),
    'snowman': ('#e0eeee', '#587984', '#d89470'),
    'subway': ('#a5c4cd', '#3f6271', '#e6ba7d'),
    'taxi': ('#edc369', '#74643e', '#e8e0b7'),
    'tomato': ('#df8e78', '#8a5850', '#89ad85'),
    'torch': ('#e7ac67', '#a45e4a', '#f7d274'),
    'whale': ('#7faebf', '#466979', '#accbd1'),
}


def component_recipes():
    if not SCENES.is_file():
        return []
    return json.loads(SCENES.read_text(encoding='utf-8'))


def _tag(parent, name, **attributes):
    return ET.SubElement(parent, f'{{{SVG}}}{name}', {key: str(value) for key, value in attributes.items()})


def _add_shape(root, markup, colors):
    graphic = ET.fromstring(markup)
    if graphic.tag != f'{{{SVG}}}svg' or graphic.attrib.get('viewBox') != '0 0 48 48':
        raise ValueError('Unexpected component drawing dimensions')
    for elem in graphic.iter():
        if elem.tag.split('}')[-1] not in ALLOWED:
            raise ValueError(f'Unexpected component node: {elem.tag}')
        for attr, value in elem.attrib.items():
            if attr.rsplit('}', 1)[-1].startswith(('on', 'href')) or 'url(' in value and 'url(#' not in value:
                raise ValueError(f'Unexpected component reference: {attr}')
            if value in colors:
                elem.set(attr, colors[value])
    group = _tag(root, 'g', transform='translate(125 63) scale(4.8)', fill='none')
    group.extend(graphic)


def draw_component(recipe):
    background, ground, shadow, ink, primary, accent, detail = PALETTES[recipe['setting']]
    primary, accent, detail = OBJECT_COLORS.get(recipe['name'], (primary, accent, detail))
    root = ET.Element(f'{{{SVG}}}svg', {'width': '960', 'height': '768', 'viewBox': '0 0 480 384'})
    _tag(root, 'rect', width=480, height=384, fill=background)
    _tag(root, 'rect', y=312, width=480, height=72, fill=ground)
    _tag(root, 'ellipse', cx=240, cy=320, rx=144, ry=20, fill=shadow)
    if recipe['setting'] == 'journey':
        for x in (17, 375):
            _tag(root, 'rect', x=x, y=341, width=87, height=4, rx=2, fill=background)
    elif recipe['setting'] == 'living':
        for x in (42, 397):
            _tag(root, 'path', d=f'M {x} 309 l -12 -15 m 12 15 l 10 -11',
                 stroke=shadow, fill='none')
    elif recipe['setting'] == 'food':
        _tag(root, 'rect', x=51, y=320, width=28, height=3, rx=2, fill=shadow)
    if recipe['name'] == 'subway':
        _tag(root, 'path', d='M 97 315 V 163 a 143 143 0 0 1 286 0 V 315',
             fill='none', stroke=shadow, **{'stroke-width': 9})
    elif recipe['name'] == 'sandstorm':
        for x, y in ((65,148), (94,233), (389,198), (412,143), (417,260), (75,268)):
            _tag(root, 'circle', cx=x, cy=y, r=3.5, fill=primary)
    elif recipe['name'] == 'barbecue':
        _tag(root, 'path', d='M 140 272 H 340 L 326 301 H 154 Z',
             fill=detail, stroke=ink, **{'stroke-width': 4})
    _add_shape(root, recipe['svg'], dict(zip(('#102030', '#405060', '#708090', '#a0b0c0'),
                                             (ink, primary, accent, detail), strict=True)))
    with TemporaryDirectory(prefix='word-vector-') as work:
        source, output = Path(work) / 'scene.svg', Path(work) / 'scene.png'
        source.write_bytes(ET.tostring(root, encoding='utf-8'))
        if shutil.which('sips'):
            command = ['sips', '-s', 'format', 'png', str(source), '--out', str(output)]
        elif shutil.which('rsvg-convert'):
            command = ['rsvg-convert', str(source), '-o', str(output)]
        else:
            raise RuntimeError('sips or rsvg-convert is needed to draw the vector scenes')
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        with Image.open(output) as rendered:
            return rendered.convert('RGB').resize((480,384), Image.Resampling.LANCZOS)
