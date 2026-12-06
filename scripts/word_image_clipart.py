"""Compose reviewed, openly licensed vector parts into study cards."""

import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

from word_image_symbols import SVG, compose_symbol, render_vector


CLIP_DATA = tuple(Path(__file__).with_name(name) for name in (
    'word_image_clipart.json',
    'word_image_mdi.json',
))
VECTOR_TAGS = {
    'g', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline',
    'defs', 'linearGradient', 'radialGradient', 'stop', 'clipPath', 'mask', 'use',
}
ATTRIBUTES = {
    'id', 'd', 'points', 'transform', 'x', 'y', 'width', 'height', 'viewBox',
    'x1', 'x2', 'y1', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'fx', 'fy',
    'fill', 'fill-rule', 'fill-opacity', 'stroke', 'stroke-width', 'stroke-linecap',
    'stroke-linejoin', 'stroke-miterlimit', 'stroke-opacity', 'stroke-dasharray',
    'stroke-dashoffset', 'opacity', 'clip-path', 'clip-rule', 'mask',
    'offset', 'stop-color', 'stop-opacity', 'gradientUnits', 'gradientTransform',
    'spreadMethod', 'clipPathUnits', 'maskUnits', 'maskContentUnits', 'display', 'visibility',
}
COLORS = {'#000000': '#243948', '#000': '#243948', 'black': '#243948'}
LOCAL_URL = re.compile(r'url\(\s*["\x27]?#([\w.:-]+)["\x27]?\s*\)')
LOCAL_ID = re.compile(r'#[\w.:-]+\Z')
XLINK = 'http://www.w3.org/1999/xlink'
UNITS = {'': 1, 'px': 1, 'pt': 96/72, 'pc': 16, 'in': 96, 'mm': 96/25.4, 'cm': 96/2.54}
FONT_TAGS = {'metadata', 'namedview', 'title', 'desc', 'text', 'tspan', 'style'}
ET.register_namespace('xlink', XLINK)


def clip_recipes():
    return [
        recipe
        for path in CLIP_DATA if path.is_file()
        for recipe in json.loads(path.read_text(encoding='utf-8'))
    ]


def geometry(markup, *, recolor=True):
    """Keep only local vector geometry and safe styling attributes."""
    source = ET.fromstring(markup)
    if source.tag != f'{{{SVG}}}svg':
        raise ValueError('Expected an SVG figure')
    viewbox = source.get('viewBox') or source.get('viewbox')
    if viewbox:
        left, top, width, height = map(float, re.split(r'[\s,]+', viewbox.strip()))
    else:
        dimensions = []
        for attr in ('width', 'height'):
            value = re.fullmatch(r'([\d.]+)([a-z]*)', source.get(attr, '').strip())
            if not value or value[2] not in UNITS:
                raise ValueError('SVG has no usable dimensions')
            dimensions.append(float(value[1]) * UNITS[value[2]])
        left, top = 0, 0
        width, height = dimensions
    if not (0 < width < 20000 and 0 < height < 20000):
        raise ValueError('SVG dimensions are outside the supported range')
    result = ET.Element(source.tag, {'viewBox': f'{left:g} {top:g} {width:g} {height:g}',
                                     'width': '768', 'height': '768'})

    def copy_attributes(element, node):
        attributes = element.attrib.copy()
        for declaration in attributes.get('style', '').split(';'):
            key, separator, value = declaration.partition(':')
            if separator:
                attributes[key.strip()] = value.strip()
        for key, value in attributes.items():
            if key in ('href', f'{{{XLINK}}}href') and node.tag.endswith(('Gradient', '}use')):
                if LOCAL_ID.fullmatch(value):
                    node.set(f'{{{XLINK}}}href', value)
                continue
            if key not in ATTRIBUTES or len(value)>240000:
                continue
            if any(symbol in value for symbol in ('\\', '<', '>', '@')):
                continue
            if 'url(' in value.lower() and not LOCAL_URL.fullmatch(value):
                continue
            node.set(key, COLORS.get(value.lower(), value) if recolor else value)

    def copy_children(original, parent):
        for child in original:
            tag = child.tag.rsplit('}', 1)[-1]
            if tag in FONT_TAGS or not child.tag.startswith(f'{{{SVG}}}'):
                continue
            if tag not in VECTOR_TAGS:
                raise ValueError(f'Unsupported SVG tag: {tag}')
            element = ET.SubElement(parent, child.tag)
            copy_attributes(child, element)
            copy_children(child, element)

    inherited = ET.SubElement(result, f'{{{SVG}}}g')
    copy_attributes(source, inherited)
    for key in ('viewBox', 'width', 'height'):
        inherited.attrib.pop(key, None)
    copy_children(source, inherited)
    return ET.tostring(result, encoding='utf-8')


def draw_clip(markup, setting):
    return compose_symbol(render_vector(geometry(markup)), setting)
