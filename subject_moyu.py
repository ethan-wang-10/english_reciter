"""Read-only Moyu mathematics courses using the existing subject account session."""

from datetime import date
import json
from pathlib import Path
import re

from flask import Blueprint, abort, current_app, jsonify

ROOT = Path(__file__).resolve().parent
IDENTIFIER = re.compile(r'[a-z0-9][a-z0-9_-]{0,95}')


class MoyuContentError(ValueError):
    """A course cannot be read safely or does not match the supported schema."""


def _text(value, maximum=5000):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise MoyuContentError('Invalid course text')
    return value


def _identifier(value):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise MoyuContentError('Invalid course identifier')
    return value


def _integer(value, minimum=0, maximum=1000000):
    if type(value) is not int or not minimum <= value <= maximum:
        raise MoyuContentError('Invalid course number')
    return value


def _list(value, maximum=100, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise MoyuContentError('Invalid course list')
    return value


def _object(value):
    if not isinstance(value, dict):
        raise MoyuContentError('Invalid course object')
    return value


def _texts(value, maximum=30, minimum=0):
    return [_text(item) for item in _list(value, maximum, minimum)]


def _unique(rows, key='id'):
    if len({row[key] for row in rows}) != len(rows):
        raise MoyuContentError('Duplicate course identifier')
    return rows


def _read_json(*parts):
    configured = Path(current_app.config.get('SUBJECT_CONTENT_DIR', ROOT / 'subject_content'))
    root = configured.resolve()
    path = root
    for part in ('math', 'moyu', *parts):
        path = path / part
        if path.is_symlink():
            raise MoyuContentError('Linked course content is not supported')
    if not path.is_file() or not path.resolve().is_relative_to(root / 'math' / 'moyu'):
        raise MoyuContentError('Course content is unavailable')
    try:
        if path.stat().st_size > 2000000:
            raise MoyuContentError('Course content is too large')
        return _object(json.loads(path.read_text(encoding='utf-8')))
    except (OSError, UnicodeError, ValueError) as error:
        if isinstance(error, MoyuContentError):
            raise
        raise MoyuContentError('Course content is unavailable') from error


def _metadata(raw):
    row = _object(raw)
    return {'id': _identifier(row.get('id')), 'number': _integer(row.get('number'), 1, 1000),
            'title': _text(row.get('title'), 200), 'description': _text(row.get('description'), 2000),
            'duration_minutes': _integer(row.get('duration_minutes'), 1, 600),
            'tags': _texts(row.get('tags', []), maximum=12)}


def _catalog():
    raw = _read_json('catalog.json')
    if type(raw.get('schema_version')) is not int or raw['schema_version'] != 1 or raw.get('subject') != 'math':
        raise MoyuContentError('Invalid course catalog')
    rows = _unique([_metadata(row) for row in _list(raw.get('courses'), 100)])
    if len({row['number'] for row in rows}) != len(rows):
        raise MoyuContentError('Duplicate course number')
    return rows


def _block(raw):
    row = _object(raw)
    kind = row.get('type')
    result = {'type': kind}
    if row.get('title') is not None:
        result['title'] = _text(row['title'], 200)
    if 'reveal' in row:
        if type(row['reveal']) is not bool:
            raise MoyuContentError('Invalid course reveal flag')
        result['reveal'] = row['reveal']
    if kind in ('text', 'callout', 'equation'):
        result['text'] = _text(row.get('text'))
    elif kind == 'bullets':
        result['items'] = _texts(row.get('items'), minimum=1)
    elif kind == 'table':
        result['headers'] = _texts(row.get('headers'), maximum=10, minimum=1)
        result['rows'] = [_texts(cells, maximum=len(result['headers']), minimum=len(result['headers']))
                          for cells in _list(row.get('rows'), 40, 1)]
    elif kind == 'diagram':
        diagram = row.get('kind')
        if not isinstance(diagram, str):
            raise MoyuContentError('Invalid course diagram')
        keys = {'transfer': ('first', 'second', 'total'),
                'division': ('small', 'large', 'divisor', 'remainder', 'quotient_small', 'quotient_large'),
                'age': ('older', 'younger', 'years', 'multiple')}.get(diagram)
        if keys is None:
            raise MoyuContentError('Invalid course diagram')
        values = _object(row.get('values'))
        result.update(kind=diagram, values={key: _integer(values.get(key)) for key in keys})
        values = result['values']
        if diagram == 'transfer' and (values['first'] + values['second'] != values['total'] or not values['total']):
            raise MoyuContentError('Invalid transfer diagram quantities')
        if diagram == 'division' and (not values['divisor'] or values['remainder'] >= values['divisor']
                or any(values[key] != values['divisor'] * values['quotient_' + key] + values['remainder']
                       for key in ('small', 'large'))):
            raise MoyuContentError('Invalid division diagram quantities')
        if diagram == 'age' and (values['multiple'] < 2 or values['older'] <= values['younger']
                or values['older'] + values['years'] != (values['younger'] + values['years']) * values['multiple']):
            raise MoyuContentError('Invalid age diagram quantities')
    else:
        raise MoyuContentError('Unsupported course block')
    return result


def _question(raw):
    row = _object(raw)
    fields = []
    for original in _list(row.get('fields'), 8, 1):
        field = _object(original)
        public = {'id': _identifier(field.get('id')), 'label': _text(field.get('label'), 200),
                  'answer': _text(field.get('answer'), 200)}
        if 'unit' in field:
            if field['unit'] == '':
                public['unit'] = ''
            else:
                public['unit'] = _text(field['unit'], 30)
        if 'accepted_answers' in field:
            public['accepted_answers'] = [_text(value, 200) for value in _list(field['accepted_answers'], 12)]
        fields.append(public)
    return {'id': _identifier(row.get('id')), 'prompt': _text(row.get('prompt')),
            'hints': _texts(row.get('hints', []), maximum=10), 'fields': _unique(fields),
            'explanation': _texts(row.get('explanation'), maximum=30, minimum=1)}


def _course(metadata):
    raw = _read_json('courses', metadata['id'] + '.json')
    if type(raw.get('schema_version')) is not int or raw['schema_version'] != 1:
        raise MoyuContentError('Unsupported course version')
    _integer(raw.get('number'), 1, 1000)
    for key in ('id', 'number', 'title', 'description'):
        if raw.get(key) != metadata[key]:
            raise MoyuContentError('Course does not match catalog')
    source = _object(raw.get('source'))
    source_date = _text(source.get('date'), 10)
    try:
        if date.fromisoformat(source_date).isoformat() != source_date:
            raise ValueError('Invalid date')
    except ValueError as error:
        raise MoyuContentError('Invalid course source date') from error
    source = {'title': _text(source.get('title'), 200), 'author': _text(source.get('author'), 200),
              'date': source_date, 'slide_count': _integer(source.get('slide_count'), 1, 1000)}
    lessons = []
    for original in _list(raw.get('lessons'), 60, 1):
        lesson = _object(original)
        slides = [_integer(value, 1, source['slide_count']) for value in _list(lesson.get('source_slides'), 1000, 1)]
        if len(slides) != len(set(slides)):
            raise MoyuContentError('Duplicate course source slide')
        lessons.append({'id': _identifier(lesson.get('id')), 'title': _text(lesson.get('title'), 200),
                        'source_slides': slides, 'intro': _text(lesson.get('intro')),
                        'blocks': [_block(block) for block in _list(lesson.get('blocks'), 40)],
                        'questions': _unique([_question(question) for question in _list(lesson.get('questions', []), 15)]),
                        'takeaways': _texts(lesson.get('takeaways', []), maximum=15)})
    return {**metadata, 'source': source, 'goals': _texts(raw.get('goals'), maximum=20, minimum=1),
            'lessons': _unique(lessons)}


def register_subject_moyu_routes(app, services):
    routes = Blueprint('subject_moyu', __name__)

    @routes.after_request
    def private_response(response):
        response.cache_control.no_store = True
        return response

    @routes.errorhandler(MoyuContentError)
    def unavailable(error):
        services.logger.error('Moyu course unavailable: %s', error)
        return jsonify({'error': 'moyu课程暂时无法读取，请稍后重试。'}), 503

    @routes.get('/api/subjects/<subject>/moyu/courses')
    @services.token_required
    def courses(username, subject):
        if subject != 'math':
            abort(404)
        items = []
        for metadata in _catalog():
            course = _course(metadata)
            items.append({**metadata, 'lesson_count': len(course['lessons']),
                          'source_slide_count': course['source']['slide_count']})
        return jsonify({'items': items, 'count': len(items)})

    @routes.get('/api/subjects/<subject>/moyu/courses/<course_id>')
    @services.token_required
    def course(username, subject, course_id):
        if subject != 'math' or not IDENTIFIER.fullmatch(course_id):
            abort(404)
        metadata = next((row for row in _catalog() if row['id'] == course_id), None)
        if metadata is None:
            abort(404)
        return jsonify({'course': _course(metadata)})

    app.register_blueprint(routes)
