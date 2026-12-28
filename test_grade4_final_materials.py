"""Curriculum paper consistency and the actual offline media shipped to students."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import wave

import pytest

import builtin_exam_catalog as catalog
from exam_preparation import ExamPreparationStore


ROOT = Path(__file__).resolve().parent
PAPER_ID = 'builtin-shanghai-grade4-u5-u10-final'
PRACTICE_IDS = [f'builtin-shanghai-grade4-u5-u10-practice-{i}' for i in range(1, 4)]


@pytest.mark.parametrize('paper_id', [PAPER_ID, *PRACTICE_IDS])
def test_final_scope_and_question_mix_are_fixed_and_gradable(tmp_path, paper_id):
    paper = catalog.public_paper(paper_id)
    assert (paper['grade'], paper['term']) == (4, 1)
    assert paper['question_count'] == 40
    assert paper['listening_count'] == 10
    assert paper['time_minutes'] == 45
    assert 'U5-U10' in paper['name']
    questions = catalog.questions(paper_id)
    assert Counter(question['type'] for question in questions) == {
        'listening_choice': 10, 'fill_blank': 12, 'rewrite': 8, 'reading_choice': 10,
    }
    store = ExamPreparationStore(tmp_path / 'exams.sqlite3')
    attempt = store.start_attempt(store.get_paper(paper_id), False, lambda *args: None)
    assert all(set(question) <= {'id', 'type', 'prompt', 'options', 'audio_url'} for question in attempt['questions'])
    answers = {issued['id']: original['answer'] for issued, original in zip(attempt['questions'], questions, strict=True)}
    assert store.submit_attempt(attempt['id'], answers)['score'] == 100


def test_final_knowledge_covers_the_six_requested_units_and_retains_the_midterm():
    material = catalog.knowledge(PAPER_ID)
    ids = {section['id'] for section in material['knowledge']['sections']}
    assert {f'u{index}' for index in range(5, 11)} <= ids
    assert not ids.intersection({'u1', 'u2', 'u3', 'u4'})
    assert material['pdf_url'].endswith('shanghai-grade4-u5-u10-review-v2.pdf')
    assert material['exam_pdf_url'].endswith('shanghai-grade4-u5-u10-final-v2.pdf')
    midterm = catalog.public_paper('builtin-shanghai-grade4-u1-u4')
    assert midterm['question_count'] == 26 and midterm['listening_count'] == 10
    assert len([question for question in catalog.questions(midterm['id']) if question['type'] != 'listening_choice']) == 16


def test_full_grade_four_unit_review_includes_pronunciation_and_original_self_checks():
    for paper_id, numbers in [('builtin-shanghai-grade4-u1-u4', range(1, 5)), (PAPER_ID, range(5, 11))]:
        sections = {s['id']: s for s in catalog.knowledge(paper_id)['knowledge']['sections']}
        for number in numbers:
            blocks = sections[f'u{number}']['blocks']
            assert any(block['title'].startswith('单元自测') for block in blocks)
            assert any('语音' in block['title'] or '重音' in block['title']
                       or '/kw/' in ' '.join(block['items']) for block in blocks)


@pytest.mark.parametrize('paper_id', [PAPER_ID, *PRACTICE_IDS])
def test_each_grade_four_final_exercises_clock_language_and_shares_the_core_units(paper_id):
    base_units = {s['id']: s for s in catalog.knowledge(PAPER_ID)['knowledge']['sections']}
    units = {s['id']: s for s in catalog.knowledge(paper_id)['knowledge']['sections']}
    for number in range(5, 11):
        key = f'u{number}'
        for block in base_units[key]['blocks']:
            assert units[key]['blocks'].count(block) == 1
    u9 = json.dumps(units['u9'], ensure_ascii=False)
    for phrase in ('half past eleven', 'ten to four', 'ten past two', 'a quarter to five',
                   'a quarter past four', 'hour hand', 'minute hand'):
        assert phrase in u9
    questions = catalog.questions(paper_id)
    clocks = [q for q in questions[:10] if 'quarter' in q['listening_text']]
    assert len(clocks) == 1
    path = ROOT / clocks[0]['audio_url'].lstrip('/')
    assert path.name.endswith('-clock-v2.wav')
    assert path.with_name(path.name.replace('-clock-v2', '')).is_file()
    assert any('past / to' in q['prompt'] for q in questions[10:22])
    assert any(' past ' in q['answer'] or ' to five' in q['answer'] for q in questions[22:30])
    assert any(' past ' in q['prompt'] or 'quarter to' in q['prompt'] for q in questions[30:])


@pytest.mark.parametrize('paper_id', [PAPER_ID, *PRACTICE_IDS])
def test_final_pdfs_and_all_ten_recordings_are_real_nonempty_assets(paper_id):
    material = catalog.knowledge(paper_id)
    for url in (material['pdf_url'], material['exam_pdf_url']):
        document = ROOT / url.lstrip('/')
        content = document.read_bytes()
        assert content.startswith(b'%PDF-') and b'%%EOF' in content[-100:]
        assert len(content) > 20000
    for question in catalog.questions(paper_id):
        if question['type'] != 'listening_choice':
            continue
        recording = ROOT / question['audio_url'].lstrip('/')
        with wave.open(str(recording)) as audio:
            assert audio.getnchannels() == 1
            assert audio.getsampwidth() == 2
            assert audio.getframerate() == 22050
            duration = audio.getnframes() / audio.getframerate()
            assert 5 < duration < 180, (recording.name, duration)
            assert any(audio.readframes(audio.getnframes())), recording.name


def test_practice_papers_have_distinct_content_media_and_six_unit_coverage():
    units = {f'u{i}' for i in range(5, 11)}
    prompts, clips, scripts, pdfs = set(), set(), set(), set()
    for paper_id in (PAPER_ID, *PRACTICE_IDS):
        material = catalog.knowledge(paper_id)
        assert material['exam_pdf_url'] not in pdfs
        pdfs.add(material['exam_pdf_url'])
        assert material['pdf_url'] == catalog.knowledge(PAPER_ID)['pdf_url']
        questions = catalog.questions(paper_id)
        if paper_id in PRACTICE_IDS:
            assert {s['id'] for s in material['knowledge']['sections']} == units
            for section in (questions[:10], questions[10:22], questions[22:30], questions[30:]):
                assert {q['unit'] for q in section} == units
            assert [q['type'] for q in questions] == (
                ['listening_choice'] * 10 + ['fill_blank'] * 12 + ['rewrite'] * 8 + ['reading_choice'] * 10
            )
            path = catalog.CATALOG_DIR / (paper_id.removeprefix('builtin-') + '.json')
            passages = {p['id']: p['text'] for p in json.loads(path.read_text(encoding='utf-8'))['reading_passages']}
            assert len(passages) == 2
            assert Counter(q['passage_id'] for q in questions[30:]) == {k: 5 for k in passages}
            for q in questions[30:]:
                assert passages[q['passage_id']] in q['prompt']
                assert q['prompt'].endswith(q['question_text'])
        for q in questions:
            assert q['prompt'] not in prompts and q['explanation'].strip()
            prompts.add(q['prompt'])
            if q['type'] in catalog.CHOICE_TYPES:
                assert len({option['text'].casefold() for option in q['options']}) == 4
            if q['type'] == 'listening_choice':
                clip = hashlib.sha256((ROOT / q['audio_url'].lstrip('/')).read_bytes()).digest()
                assert clip not in clips and q['listening_text'] not in scripts
                clips.add(clip)
                scripts.add(q['listening_text'])


def test_practice_history_and_mistakes_are_scoped_to_the_selected_paper(tmp_path):
    store = ExamPreparationStore(tmp_path / 'exams.sqlite3')
    for i, paper_id in enumerate(PRACTICE_IDS, 1):
        questions = catalog.questions(paper_id)
        attempt = store.start_attempt(store.get_paper(paper_id), False, lambda *args: None)
        answers = {issued['id']: q['accepted_answers'][-1] if 'accepted_answers' in q else q['answer']
                   for issued, q in zip(attempt['questions'][i:], questions[i:], strict=True)}
        assert store.submit_attempt(attempt['id'], answers)['score'] == 100 - 2.5 * i
    summaries = {p['id']: p for p in store.list_papers()}
    assert summaries[PAPER_ID]['attempt_count'] == store.mistake_count(PAPER_ID) == 0
    for i, paper_id in enumerate(PRACTICE_IDS, 1):
        assert summaries[paper_id]['attempt_count'] == 1
        assert summaries[paper_id]['last_score'] == 100 - 2.5 * i
        assert store.mistake_count(paper_id) == i


def test_midterm_has_its_own_complete_exam_pdf_and_ten_distinct_recordings():
    paper_id = 'builtin-shanghai-grade4-u1-u4'
    material = catalog.knowledge(paper_id)
    document = ROOT / material['exam_pdf_url'].lstrip('/')
    assert document.read_bytes().startswith(b'%PDF-')
    recordings = [question for question in catalog.questions(paper_id) if question['type'] == 'listening_choice']
    assert len(recordings) == 10
    for question in recordings:
        assert '/shanghai-grade4-midterm-normal/' in question['audio_url']
        with wave.open(str(ROOT / question['audio_url'].lstrip('/'))) as audio:
            assert audio.getnframes() > 5 * audio.getframerate()
            assert audio.getframerate() == 22050
