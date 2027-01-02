"""Moyu courses use shared auth and remain independent of student learning data."""

from copy import deepcopy
import json
from pathlib import Path

import pytest

from test_subject_portal import subject_app, login
from subject_moyu import _catalog, _course


ROOT = Path(__file__).resolve().parent
PREFIX = '/api/subjects/math/moyu/courses'
CHINESE = '/api/subjects/chinese/moyu/courses'


def sample_course():
    return {'schema_version': 1, 'id': 'course-1', 'number': 1, 'title': '课程1：数量关系',
            'description': '从算式和图中理解不变量。',
            'source': {'title': 'Moyu培训数学（1）', 'author': '吴增青', 'date': '2026-11-29', 'slide_count': 36},
            'goals': ['给中间结果起名字。'],
            'lessons': [{'id': 'transfer', 'title': '转组与人数差', 'source_slides': [5, 6],
                         'intro': '一人转组，人数差怎样变化？',
                         'blocks': [{'type': 'text', 'text': '总人数不变。'},
                                    {'type': 'callout', 'title': '想一想', 'text': '相等还不够。'},
                                    {'type': 'equation', 'text': '224 + 145 = 369'},
                                    {'type': 'bullets', 'items': ['A减1。', 'B加1。']},
                                    {'type': 'table', 'headers': ['A', 'B'], 'rows': [['184', '185']]},
                                    {'type': 'diagram', 'kind': 'transfer', 'values': {'first': 224, 'second': 145, 'total': 369}}],
                         'questions': [{'id': 'least', 'prompt': '至少有多少人从A转到B，A才比B少？',
                                        'hints': ['少一人再试。'],
                                        'fields': [{'id': 'people', 'label': '转组人数', 'answer': '40', 'unit': '人'}],
                                        'explanation': ['转40人后A184人、B185人。']}],
                         'takeaways': ['一人转组使人数差减少2。']}]}


def install_course(state, course=None):
    course = deepcopy(course or sample_course())
    folder = state.content_dir / 'math/moyu'
    (folder / 'courses').mkdir(parents=True, exist_ok=True)
    metadata = {key: course[key] for key in ('id', 'number', 'title', 'description')}
    metadata.update(duration_minutes=40, tags=['数量关系', '不变量'])
    (folder / 'catalog.json').write_text(json.dumps({'schema_version': 1, 'subject': 'math', 'courses': [metadata]}, ensure_ascii=False))
    (folder / 'courses' / (course['id'] + '.json')).write_text(json.dumps(course, ensure_ascii=False))
    return folder, course


@pytest.mark.parametrize('suffix', ['', '/course-1'])
def test_course_endpoints_require_shared_account_auth(subject_app, suffix):
    state = subject_app
    install_course(state)
    for headers in ({}, {'Authorization': 'Bearer fake'}):
        response = state.client.get(PREFIX + suffix, headers=headers)
        assert response.status_code == 401
        assert 'no-store' in response.headers['Cache-Control']


@pytest.mark.parametrize('username', ['alice', 'bob', 'alice_parent'])
def test_students_and_parents_read_the_same_course_without_creating_records(subject_app, username):
    state = subject_app
    _, original = install_course(state)
    headers = login(state, username)
    response = state.client.get(PREFIX, headers=headers)
    assert response.status_code == 200
    payload = response.get_json()
    assert payload['count'] == 1
    assert payload['items'][0]['lesson_count'] == 1
    assert payload['items'][0]['source_slide_count'] == 36
    assert 'lessons' not in payload['items'][0] and 'questions' not in payload['items'][0]
    response = state.client.get(PREFIX + '/course-1', headers=headers)
    assert response.status_code == 200
    course = response.get_json()['course']
    assert course['source'] == original['source']
    assert course['lessons'] == original['lessons']
    assert 'no-store' in response.headers['Cache-Control']
    assert not (state.data_dir / 'alice').exists()
    assert not (state.data_dir / 'bob').exists()
    assert not (state.data_dir / 'alice_parent').exists()
    assert state.client.get('/api/subjects/math/records', headers=headers).get_json()['items'] == []
    assert state.client.post(PREFIX + '/course-1', json={}, headers=headers).status_code == 405


@pytest.mark.parametrize('path', [
    '/api/subjects/english/moyu/courses', '/api/subjects/history/moyu/courses',
    PREFIX + '/unknown-course', PREFIX + '/BAD_ID', PREFIX + '/%2E%2E',
    PREFIX + '/%2Fetc%2Fpasswd', PREFIX + '/course-1.json',
])
def test_other_subjects_and_non_catalog_paths_are_not_courses(subject_app, path):
    state = subject_app
    install_course(state)
    response = state.client.get(path, headers=login(state))
    assert response.status_code == 404


@pytest.mark.parametrize('mutation', [
    lambda c: c.update(schema_version=True),
    lambda c: c.update(id='../course-1'),
    lambda c: c.update(number=True),
    lambda c: c['source'].update(slide_count=False),
    lambda c: c['source'].update(date='2026-02-30'),
    lambda c: c['lessons'].append(deepcopy(c['lessons'][0])),
    lambda c: c['lessons'][0].update(source_slides=[37]),
    lambda c: c['lessons'][0].update(source_slides=[1, 1]),
    lambda c: c['lessons'][0]['blocks'].append({'type': 'html', 'text': '<script>bad()</script>'}),
    lambda c: c['lessons'][0]['blocks'].append({'type': 'diagram', 'kind': [], 'values': {}}),
    lambda c: c['lessons'][0]['blocks'][-1]['values'].update(total=368),
    lambda c: c['lessons'][0]['blocks'][4].update(rows=[['only one cell']]),
    lambda c: c['lessons'][0]['questions'][0]['fields'].append(deepcopy(c['lessons'][0]['questions'][0]['fields'][0])),
    lambda c: c['lessons'][0]['questions'][0].update(explanation=[]),
])
def test_malformed_course_is_unavailable_without_exposing_filesystem_paths(subject_app, mutation):
    state = subject_app
    folder, course = install_course(state)
    mutation(course)
    original = json.dumps(course, ensure_ascii=False)
    path = folder / 'courses/course-1.json'
    path.write_text(original)
    response = state.client.get(PREFIX + '/course-1', headers=login(state))
    assert response.status_code == 503
    assert set(response.get_json()) == {'error'}
    assert str(folder) not in response.get_data(as_text=True)
    assert path.read_text() == original


@pytest.mark.parametrize('name', ['catalog.json', 'courses/course-1.json'])
def test_bad_json_is_not_silently_replaced(subject_app, name):
    state = subject_app
    folder, _ = install_course(state)
    path = folder / name
    path.write_text('{invalid')
    assert state.client.get(PREFIX, headers=login(state)).status_code == 503
    assert path.read_text() == '{invalid'


@pytest.mark.parametrize('name', ['catalog.json', 'courses/course-1.json', 'courses'])
def test_linked_course_files_or_folder_cannot_escape_content_root(subject_app, tmp_path, name):
    state = subject_app
    folder, _ = install_course(state)
    original = folder / name
    outside = tmp_path / ('outside-' + original.name)
    original.rename(outside)
    original.symlink_to(outside, target_is_directory=outside.is_dir())
    response = state.client.get(PREFIX, headers=login(state))
    assert response.status_code == 503
    assert str(outside) not in response.get_data(as_text=True)


def test_only_supported_plain_text_fields_are_returned(subject_app):
    state = subject_app
    course = sample_course()
    course.update(html='<iframe></iframe>', download_url='https://example.invalid/anything', secret='private')
    course['lessons'][0]['blocks'][0].update(html='<script>bad()</script>', url='file:///etc/passwd')
    install_course(state, course)
    response = state.client.get(PREFIX + '/course-1', headers=login(state))
    assert response.status_code == 200
    payload = response.get_json()['course']
    assert not {'html', 'download_url', 'secret'} & set(payload)
    assert not {'html', 'url'} & set(payload['lessons'][0]['blocks'][0])


def test_diagram_quantities_must_support_the_lesson_explanation(subject_app):
    state = subject_app
    course = sample_course()
    course['lessons'][0]['blocks'] += [
        {'type': 'diagram', 'kind': 'division', 'values': {'small': 413, 'large': 473, 'divisor': 15,
          'remainder': 8, 'quotient_small': 27, 'quotient_large': 31}},
        {'type': 'diagram', 'kind': 'age', 'values': {'older': 38, 'younger': 10, 'years': 4, 'multiple': 3}},
    ]
    folder, _ = install_course(state, course)
    headers = login(state)
    assert state.client.get(PREFIX + '/course-1', headers=headers).status_code == 200
    course['lessons'][0]['blocks'][-1]['values']['years'] = 14
    (folder / 'courses/course-1.json').write_text(json.dumps(course))
    assert state.client.get(PREFIX + '/course-1', headers=headers).status_code == 503


def test_course_one_covers_all_source_slides_with_correct_worked_quantities(subject_app):
    state = subject_app
    state.app.config['SUBJECT_CONTENT_DIR'] = ROOT / 'subject_content'
    with state.app.app_context():
        metadata = next(row for row in _catalog('math') if row['id'] == 'moyu-math-course-1')
        course = _course('math', metadata)
    assert course['id'] == 'moyu-math-course-1' and course['number'] == 1
    assert course['source']['slide_count'] == 36 and len(course['lessons']) == 8
    assert set(slide for lesson in course['lessons'] for slide in lesson['source_slides']) == set(range(1, 37))
    questions = {q['id']: q for lesson in course['lessons'] for q in lesson['questions']}
    assert len(questions) == 7
    values = {identifier: {field['id']: int(field['answer']) for field in question['fields']}
              for identifier, question in questions.items()}
    assert values['meal-count'] == {'meal_a': 224, 'meal_b': 145}
    assert 224 // 2 * 3 + 33 == 369 and 224 + 145 == 369
    meal_transfer = values['meal-transfer']['minimum_transfer']
    assert meal_transfer == 40 and 224 - meal_transfer < 145 + meal_transfer
    assert 224 - (meal_transfer - 1) >= 145 + meal_transfer - 1
    books = values['book-transfer']
    assert books == {'shelf_a': 90, 'shelf_b': 60, 'minimum_transfer': 16}
    assert books['shelf_a'] // 2 * 3 + 15 == 150
    assert 90 - 16 < 60 + 16 and 90 - 15 == 60 + 15
    division = values['division-original']
    assert division == {'divisor': 15, 'remainder': 8}
    assert divmod(413, division['divisor']) == (27, division['remainder'])
    assert divmod(473, division['divisor']) == (31, division['remainder'])
    assert 31 - 27 == 4 and 473 - 413 == 4 * division['divisor']
    age = values['age-future']
    assert age == {'years': 4, 'younger': 14, 'older': 42}
    assert age['younger'] == 10 + age['years'] and age['older'] == 38 + age['years']
    assert age['older'] == 3 * age['younger'] and age['older'] - age['younger'] == 28
    candy = values['candy-homework']
    assert candy == {'children': 10, 'candies': 62}
    assert candy['candies'] - 5 * candy['children'] == 12
    assert 7 * candy['children'] - candy['candies'] == 8
    response = state.client.get(PREFIX, headers=login(state))
    assert response.status_code == 200
    assert response.get_json()['items'][0]['lesson_count'] == 8


@pytest.mark.parametrize('username', ['alice', 'alice_parent'])
def test_published_courses_are_readable_together_without_creating_learning_data(subject_app, username):
    state = subject_app
    state.app.config['SUBJECT_CONTENT_DIR'] = ROOT / 'subject_content'
    headers = login(state, username)
    response = state.client.get(PREFIX, headers=headers)
    assert response.status_code == 200
    catalog = response.get_json()
    published = {item['id']: item for item in catalog['items']}
    assert catalog['count'] == len(published) == 2
    assert published['moyu-math-course-1']['number'] == 1
    assert published['moyu-math-course-1']['source_slide_count'] == 36
    assert published['moyu-math-course-2']['number'] == 2
    assert published['moyu-math-course-2']['source_slide_count'] == 19
    for identifier, metadata in published.items():
        response = state.client.get(PREFIX + '/' + identifier, headers=headers)
        assert response.status_code == 200
        assert 'no-store' in response.headers['Cache-Control']
        course = response.get_json()['course']
        original = json.loads((ROOT / 'subject_content/math/moyu/courses' / (identifier + '.json')).read_text())
        assert course['lessons'] == original['lessons']
        assert course['source'] == original['source']
        assert len(course['lessons']) == metadata['lesson_count'] == 8
    assert not (state.data_dir / 'alice').exists()
    assert not (state.data_dir / 'alice_parent').exists()
    assert state.client.get('/api/subjects/math/records', headers=headers).get_json()['items'] == []


def test_course_two_enumerates_every_case_and_keeps_only_cases_satisfying_all_conditions(subject_app):
    state = subject_app
    state.app.config['SUBJECT_CONTENT_DIR'] = ROOT / 'subject_content'
    with state.app.app_context():
        metadata = next(row for row in _catalog('math') if row['id'] == 'moyu-math-course-2')
        course = _course('math', metadata)
    assert course['number'] == 2
    assert course['source']['slide_count'] == 19
    assert len(course['lessons']) == 8
    assert {page for lesson in course['lessons'] for page in lesson['source_slides']} == set(range(1, 20))
    questions = {q['id']: q for lesson in course['lessons'] for q in lesson['questions']}
    assert len(questions) == 7
    answers = {identifier: {field['id']: field['answer'] for field in question['fields']}
               for identifier, question in questions.items()}
    assert {key: int(value) for key, value in answers['walking-distance'].items()} == {'approach': 10 - 3, 'away': 10 + 3}
    segment_lengths = {abs(0 - coordinate) for coordinate in range(-3, 12) if abs(8 - coordinate) == 3}
    assert segment_lengths == {5, 11}
    assert {int(value) for value in answers['segment-length'].values()} == segment_lengths
    dividends = {number for number in range(0, 25) if number // 5 == 3}
    assert dividends == {15, 16, 17, 18, 19}
    assert {int(value) for value in answers['dividend-remainders'].values()} == dividends
    for remainder in range(5):
        assert int(answers['dividend-remainders']['r' + str(remainder)]) == 5 * 3 + remainder
    strictly_nonzero = {number for number in dividends if number % 5 != 0}
    assert strictly_nonzero == {16, 17, 18, 19}
    assert {key: int(value) for key, value in answers['nonzero-remainders'].items()} == {
        'minimum': min(strictly_nonzero), 'maximum': max(strictly_nonzero), 'count': len(strictly_nonzero)}

    # Enumerate all possible nonnegative whole-match records independently.
    possible_records = {(wins, draws, losses)
                        for wins in range(5) for draws in range(5) for losses in range(5)
                        if wins + draws + losses == 4 and 3 * wins + draws == 6}
    assert possible_records == {(1, 3, 0), (2, 0, 2)}
    football = {key: int(value) for key, value in answers['football-wins'].items()}
    assert {(football['win1'], football['draw1'], football['loss1']),
            (football['win2'], football['draw2'], football['loss2'])} == possible_records
    assert football['win1'] < football['win2']
    crosscheck = {key: int(value) for key, value in answers['football-crosscheck'].items()}
    assert {(crosscheck['valid_draw0'], 0, 4 - crosscheck['valid_draw0']),
            (crosscheck['valid_draw3'], 3, 1 - crosscheck['valid_draw3'])} == possible_records

    # Evaluate each person's exact statement under every proposed culprit.
    truth_counts = {culprit: sum([culprit == '乙', culprit != '乙', culprit != '丙'])
                    for culprit in ('甲', '乙', '丙')}
    assert truth_counts == {'甲': 2, '乙': 2, '丙': 1}
    allowed_culprits = [culprit for culprit, true_count in truth_counts.items() if true_count == 1]
    assert allowed_culprits == [answers['vase-truth']['culprit']] == ['丙']
    assert answers['vase-truth']['truth_teller'] == '乙'
    culprit = allowed_culprits[0]
    statements = [culprit == '乙', culprit != '乙', culprit != '丙']
    assert [speaker for speaker, true in zip(('甲', '乙', '丙'), statements) if true] == ['乙']


@pytest.mark.parametrize('reveal', [True, False])
def test_course_classification_table_preserves_explicit_reveal_setting(subject_app, reveal):
    state = subject_app
    course = sample_course()
    course['lessons'][0]['blocks'][4]['reveal'] = reveal
    install_course(state, course)
    response = state.client.get(PREFIX + '/course-1', headers=login(state))
    assert response.status_code == 200
    block = response.get_json()['course']['lessons'][0]['blocks'][4]
    assert block['type'] == 'table'
    assert block['reveal'] is reveal
    assert block['rows'] == [['184', '185']]


@pytest.mark.parametrize('reveal', [1, 'true', None, []])
def test_course_reveal_setting_requires_an_actual_boolean(subject_app, reveal):
    state = subject_app
    course = sample_course()
    course['lessons'][0]['blocks'][4]['reveal'] = reveal
    install_course(state, course)
    response = state.client.get(PREFIX + '/course-1', headers=login(state))
    assert response.status_code == 503
    assert set(response.get_json()) == {'error'}


@pytest.mark.parametrize('username', ['alice', 'alice_parent'])
def test_chinese_course_is_separate_authenticated_and_covers_the_source(subject_app, username):
    state = subject_app
    state.app.config['SUBJECT_CONTENT_DIR'] = ROOT / 'subject_content'
    identifier = 'moyu-chinese-course-1'
    path = CHINESE + '/' + identifier
    for url in (CHINESE, path):
        response = state.client.get(url)
        assert response.status_code == 401
        assert 'no-store' in response.headers['Cache-Control']
    headers = login(state, username)
    catalog = state.client.get(CHINESE, headers=headers).get_json()
    assert [item['id'] for item in catalog['items']] == [identifier, 'moyu-chinese-course-2']
    item = catalog['items'][0]
    assert item['number'] == 1 and item['source_slide_count'] == 16
    assert 'lessons' not in item
    response = state.client.get(path, headers=headers)
    assert response.status_code == 200 and 'no-store' in response.headers['Cache-Control']
    course = response.get_json()['course']
    original = json.loads((ROOT / 'subject_content/chinese/moyu/courses' / (identifier + '.json')).read_text())
    lessons = course['lessons']
    assert lessons == original['lessons'] and course['source'] == original['source']
    assert len(lessons) == item['lesson_count'] == 8
    assert {page for lesson in lessons for page in lesson['source_slides']} == set(range(1, 17))
    assert sum(len(lesson['questions']) for lesson in lessons) == 6
    assert [part['label'] for part in lessons[4]['blocks'][0]['parts']] == ['开场', '起因', '高潮', '过渡', '感想']
    assignment = lessons[-1]['blocks'][0]
    assert (assignment['minimum_han'], assignment['maximum_han']) == (150, 200)
    assert len(assignment['topics']) == 4 and len(assignment['checklist']) == 3
    assert assignment['avoid'] == ['很着急', '很生气', '很困难', '非常努力', '真开心', '真倒霉']
    assert state.client.get(PREFIX + '/' + identifier, headers=headers).status_code == 404
    assert state.client.get(CHINESE + '/moyu-math-course-1', headers=headers).status_code == 404
    assert state.client.post(path, headers=headers, json={}).status_code == 405
    assert not (state.data_dir / username).exists()
    assert not (state.data_dir / 'alice').exists()


def test_chinese_course_two_covers_the_second_workshop_and_exposes_writing_tasks(subject_app):
    state = subject_app
    state.app.config['SUBJECT_CONTENT_DIR'] = ROOT / 'subject_content'
    headers = login(state)
    response = state.client.get(CHINESE + '/moyu-chinese-course-2', headers=headers)
    assert response.status_code == 200
    course = response.get_json()['course']
    assert course['number'] == 2 and course['source']['slide_count'] == 2
    assert len(course['lessons']) == 3
    assert {page for lesson in course['lessons'] for page in lesson['source_slides']} == {1, 2}
    assert [lesson['id'] for lesson in course['lessons']] == ['trim', 'show', 'discovery']
    assert [len(lesson['questions']) for lesson in course['lessons']] == [1, 1, 1]
    assignments = [lesson['blocks'][-1] for lesson in course['lessons']]
    assert [block['type'] for block in assignments] == ['composition', 'composition', 'composition']
    assert [(block['minimum_han'], block['maximum_han']) for block in assignments] == [(60, 80), (40, 120), (10, 70)]
    assert [len(block['topics']) for block in assignments] == [1, 1, 3]
    assert '非常开心' in assignments[1]['avoid'] and '非常着急' in assignments[1]['avoid']
    assert '原来' in assignments[2]['checklist'][2]
    assert not (state.data_dir / 'alice').exists()


def test_chinese_route_rejects_wrong_catalog_subject_and_linked_folder(subject_app):
    state = subject_app
    folder, _ = install_course(state)
    headers = login(state)
    (state.content_dir / 'chinese/moyu').symlink_to(folder, target_is_directory=True)
    assert state.client.get(CHINESE, headers=headers).status_code == 503
    (state.content_dir / 'chinese/moyu').unlink()
    folder.rename(state.content_dir / 'chinese/moyu')
    assert state.client.get(CHINESE, headers=headers).status_code == 503


@pytest.mark.parametrize('mutation', [
    lambda c: c['lessons'][0]['questions'][0].update(fields=[]),
    lambda c: c['lessons'][0]['questions'][0]['choices'].pop(),
    lambda c: c['lessons'][0]['questions'][0]['choices'][0].update(feedback=''),
    lambda c: c['lessons'][2]['blocks'][0].update(progressive=1),
    lambda c: c['lessons'][4]['blocks'][0]['parts'][0].update(note=[]),
    lambda c: c['lessons'][-1]['blocks'][0].update(maximum_han=149),
    lambda c: c['lessons'][-1]['blocks'][0]['topics'][0].update(id='lace'),
    lambda c: c['lessons'][-1]['blocks'][0].update(checklist=[]),
    lambda c: c['lessons'][-1]['blocks'].append(c['lessons'][-1]['blocks'][0]),
])
def test_invalid_reading_exercises_do_not_leak_internal_details(subject_app, mutation):
    state = subject_app
    source = ROOT / 'subject_content/chinese/moyu'
    folder = state.content_dir / 'chinese/moyu'
    (folder / 'courses').mkdir(parents=True)
    (folder / 'catalog.json').write_bytes((source / 'catalog.json').read_bytes())
    filename = 'courses/moyu-chinese-course-1.json'
    course = json.loads((source / filename).read_text())
    mutation(course)
    (folder / filename).write_text(json.dumps(course))
    response = state.client.get(CHINESE, headers=login(state))
    assert response.status_code == 503 and set(response.get_json()) == {'error'}
    assert str(folder) not in response.get_data(as_text=True)
