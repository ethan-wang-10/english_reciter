"""Keep the Shanghai English unit reviews, self-checks and printable editions in sync."""

from pathlib import Path
import re
import wave

import pytest

import builtin_exam_catalog as catalog


ROOT = Path(__file__).resolve().parent
UNITS = {
    'grade5-term1-midterm': ['u1', 'u2', 'u3', 'u4'],
    'grade5-term1-final': ['u5', 'u6', 'u7', 'u8', 'u9', 'u10'],
    'grade7-term1-midterm': ['starter', 'u1', 'u2', 'u3'],
    'grade7-term1-final': ['u4', 'u5', 'u6'],
}


def compact(text):
    return re.sub(r'\s+', '', text)


@pytest.mark.parametrize('name', UNITS)
def test_unit_review_and_archived_recordings(name):
    paper = 'builtin-shanghai-' + name
    review = catalog.knowledge(paper)
    units = [s for s in review['knowledge']['sections'] if s['id'] in UNITS[name]]
    assert [s['id'] for s in units] == UNITS[name]
    for unit in units:
        blocks = unit['blocks']
        assert any('课本第' in b['title'] for b in blocks)
        assert any('语音' in b['title'] or '辨音' in b['title'] for b in blocks)
        assert any('项目' in b['title'] or '任务' in b['title'] for b in blocks)
        assert [b for b in blocks if b.get('self_check')] == [blocks[-1]]
        assert len(blocks[-1]['items']) == 2 and all(blocks[-1]['items'])
    clips = [ROOT / q['audio_url'].lstrip('/') for q in catalog.questions(paper)
             if q.get('audio_file', '').endswith('-review-v2.wav')]
    assert len(clips) == 1
    clip = clips[0]
    assert clip.with_name(clip.name.replace('-review-v2', '')).is_file()
    with wave.open(str(clip)) as audio:
        assert (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) == (22050, 1, 2)
        pcm = audio.readframes(audio.getnframes())
        edge = audio.getframerate()
        middle = len(pcm) // 2
        first, second = pcm[edge:middle-2*edge], pcm[middle+2*edge:-edge]
        assert any(first) and first == second
        assert not any(pcm[middle-2*edge:middle+2*edge])


def test_language_points_missing_from_older_catalogs_have_practice():
    def content(name):
        pid = 'builtin-shanghai-' + name
        units = {s['id']: str(s) for s in catalog.knowledge(pid)['knowledge']['sections']}
        return units, str(catalog.questions(pid))

    units, quiz = content('grade5-term1-midterm')
    assert 'easier' in units['u1'] and 'easier' in quiz
    units, quiz = content('grade5-term1-final')
    assert 'Try my best' in units['u6'] and 'Rise to the challenge' not in units['u6']
    assert 'Don’t 加动词原形' in units['u5'] and "Don't ________ (use)" in quiz
    assert '姓名' in units['u7'] and 'Mr Li, a scientist' in quiz
    units, quiz = content('grade7-term1-midterm')
    assert all(phrase in units['starter'] and phrase in quiz
               for phrase in ('Break a leg', 'under the weather'))
    units, quiz = content('grade7-term1-final')
    assert all(word in units['u6'].lower() and word in quiz.lower()
               for word in ('both', 'neither', 'all', 'none'))


@pytest.mark.parametrize('name', UNITS)
def test_printed_questions_and_unit_checks_match_online_material(name):
    pypdf = pytest.importorskip('pypdf')
    paper = 'builtin-shanghai-' + name
    material = catalog.knowledge(paper)

    def pages(key):
        doc = pypdf.PdfReader(ROOT / material[key].lstrip('/'))
        result = [compact(page.extract_text()) for page in doc.pages]
        assert all(t and '\x00' not in t and '\ufffd' not in t for t in result)
        return result

    handbook = pages('pdf_url')
    sections = material['knowledge']['sections']
    assert len(handbook) == len(sections) + 2
    for section, page in zip(sections, handbook[1:-1], strict=True):
        assert compact(section['title']) in page
        for block in section['blocks']:
            assert compact(block['title']) in page
            for index, item in enumerate(block['items']):
                answer = block.get('self_check') and index == 1
                assert compact(item) in (handbook[-1] if answer else page)
                if answer:
                    assert compact(item) not in page
    exam = pages('exam_pdf_url')
    assert len(exam) == 12
    student = ''.join(exam[:6])
    key = ''.join(exam[6:10])
    scripts = ''.join(exam[10:])
    assert '参考答案与解析' not in student and 'ANSWERKEY' not in student
    for number, q in enumerate(catalog.questions(paper), 1):
        stem = q.get('question_text', q['prompt'])
        assert compact(f'{number}. {stem}') in student
        assert compact(q['explanation']) in key
        answer = q['answer']
        for index, option in enumerate(q.get('options', [])):
            choice = chr(65 + index) + '. ' + option['text']
            assert compact(choice) in student
            if option['id'] == q['answer']:
                answer = choice
        assert compact(f'{number}. {answer}') in key
        if 'listening_text' in q:
            assert compact(q['listening_text']) in scripts
            assert compact(q['listening_text']) not in student
