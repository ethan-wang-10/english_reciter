"""Draw vocabulary scenes from reviewed Mulberry symbol geometry."""

import json
from html import escape
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from PIL import Image

from word_image_scenes import scenery


DATA = Path(__file__).with_name('word_image_symbols.json')
SOURCE_URL = 'https://github.com/mulberrysymbols/mulberry-symbols'
LICENSE_URL = 'https://creativecommons.org/licenses/by-sa/4.0/'
SVG = 'http://www.w3.org/2000/svg'
ALLOWED_TAGS = {'svg', 'g', 'path', 'circle', 'ellipse'}
ALLOWED_ATTRIBUTES = {
    'viewBox', 'width', 'height', 'd', 'fill', 'fill-rule', 'fill-opacity',
    'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'stroke-miterlimit',
    'stroke-opacity', 'stroke-dasharray', 'opacity', 'transform', 'cx', 'cy', 'r', 'rx', 'ry',
}
COLORS = {
    '#000': '#243948', '#000000': '#243948', '#231f20': '#243948',
    '#fff': '#faf6e9', '#ffffff': '#faf6e9', 'white': '#faf6e9',
    'black': '#243948',
}
ET.register_namespace('', SVG)


def symbol_recipes():
    return json.loads(DATA.read_text(encoding='utf-8')) if DATA.is_file() else []


def format_symbol(markup):
    source = ET.fromstring(markup)
    bounds = source.get('viewBox', '').split()
    if source.tag != f'{{{SVG}}}svg' or len(bounds) != 4:
        raise ValueError('Invalid Mulberry symbol')
    left, top, width, height = map(float, bounds)
    if not (0 < width < 20000 and 0 < height < 20000):
        raise ValueError('Invalid Mulberry symbol dimensions')
    root = ET.Element(source.tag, {'viewBox': f'{left:g} {top:g} {width:g} {height:g}',
                                   'width': '768', 'height': '768'})

    def render_children(original, clean):
        for child in original:
            tag = child.tag.split('}')[-1]
            if tag in {'title', 'desc', 'text', 'metadata', 'style'}:
                continue
            if tag not in ALLOWED_TAGS or tag == 'svg':
                raise ValueError(f'Unsupported symbol geometry: {tag}')
            attributes = {}
            for name, value in child.attrib.items():
                if name in ALLOWED_ATTRIBUTES:
                    if 'url(' in value.lower() or len(value) > 250000:
                        raise ValueError(f'Invalid symbol attribute: {name}')
                    attributes[name] = COLORS.get(value.lower(), value)
            elem = ET.SubElement(clean, f'{{{SVG}}}{tag}', attributes)
            render_children(child, elem)

    render_children(source, root)
    return ET.tostring(root, encoding='utf-8')


def render_vector(markup):
    with TemporaryDirectory(prefix='word-symbol-') as work:
        source = Path(work) / 'symbol.svg'
        target = source.with_suffix('.png')
        source.write_bytes(markup)
        if shutil.which('rsvg-convert'):
            command = ['rsvg-convert', '-o', str(target), str(source)]
        elif shutil.which('sips'):
            command = ['sips', '-s', 'format', 'png', str(source), '--out', str(target)]
        else:
            raise RuntimeError('rsvg-convert or sips is needed to draw the symbols')
        subprocess.run(command, check=True, capture_output=True, timeout=15)
        with Image.open(target) as rendered:
            symbol = rendered.convert('RGBA')
    box = symbol.getchannel('A').getbbox()
    if box is None:
        raise ValueError('Empty Mulberry symbol')
    return symbol.crop(box)


def render_symbol(markup):
    return render_vector(format_symbol(markup))


def compose_symbol(symbol, setting):
    if setting == 'living':
        art = scenery('#f4eddb', '#e1e5d0', '#cfd9c4')
    elif setting == 'food':
        art = scenery('#f4e9d9', '#eadeca', '#dfcdb4')
    elif setting == 'motion':
        art = scenery('#e5eff0', '#d7e6e6', '#bed4d7')
    else:
        art = scenery('#eef0e5', '#dfe6d9', '#cedacc')
    art.ellipse((105,294,375,328), '#bdbfb0')
    body = symbol.copy()
    body.thumbnail((279,234), Image.Resampling.LANCZOS)
    softened = Image.blend(body, Image.new('RGBA', body.size, '#d2c8ae'), .09)
    softened.putalpha(body.getchannel('A'))
    picture = art.frame()
    picture.paste(softened, (240-softened.width//2, 302-softened.height), softened)
    return picture


def draw_symbol(markup, setting, source):
    picture = compose_symbol(render_symbol(markup), setting)
    credit = 'Mulberry Symbols (c) 2018-2026 Steve Lee. Recolored and composed for English Reciter.'
    picture.info['xmp'] = (
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
        '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        '<rdf:Description xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:cc="http://creativecommons.org/ns#" '
        f'dc:source="{escape(SOURCE_URL + source)}" dc:rights="{escape(credit)}" '
        f'cc:license="{LICENSE_URL}"/></rdf:RDF></x:xmpmeta>'
    ).encode('utf-8')
    return picture
