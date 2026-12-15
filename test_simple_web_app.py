"""Flask 入口的轻量契约与静态资源测试。"""

import json
import os
import sys
import tempfile
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone
from io import BytesIO
from types import SimpleNamespace

import pytest


_WEB_DATA_DIR = tempfile.TemporaryDirectory(prefix="english-reciter-web-test-")
os.environ["ENGLISH_RECITER_DATA_DIR"] = _WEB_DATA_DIR.name

import simple_web_app as web  # noqa: E402
from reciter import Word  # noqa: E402


class _SemanticReciter:
    def __init__(self, exercise_type='context'):
        self.config = SimpleNamespace(MAX_SUCCESS_COUNT=8)
        self.word = SimpleNamespace(
            english='benefit',
            chinese='n. 益处；好处',
            example='Exercise brings many benefits._锻炼带来许多好处。',
            success_count=0,
            review_count=0,
            next_review_date=date.today(),
        )
        self.task_item = {
            'item_id': 'item-1',
            'word_key': 'benefit',
            'exercise_type': exercise_type,
            'status': 'pending',
            'phase': 'main',
            'attempts': 0,
        }
        self.mastered_words = []
        self.saved = 0
        self.last_apply = None
        self.unavailable_exercise_types = set()

    def resolve_daily_task_item(self, task_id, item_id, word_id, event_id=''):
        if task_id != 'task-1' or item_id != 'item-1':
            return None
        if word_id and self.word_state_key(word_id) != self.task_item['word_key']:
            return None
        return self.task_item

    def find_word(self, word_id, include_mastered=True):
        return self.word if self.word_state_key(word_id) == 'benefit' else None

    def word_state_key(self, value):
        return str(getattr(value, 'english', value) or '').strip().casefold()

    def save_learning_data(self, backup=False):
        self.saved += 1

    def task_attempt_count(self, item):
        return int((item or {}).get('attempts') or 0)

    def mark_exercise_unavailable(self, word, exercise_type):
        before = len(self.unavailable_exercise_types)
        self.unavailable_exercise_types.add(exercise_type)
        return len(self.unavailable_exercise_types) != before

    def apply_scored_review_attempt(self, word, **kwargs):
        self.last_apply = kwargs
        attempt_limit = web.exercise_attempt_limit(kwargs.get('exercise_type', 'spelling'))
        attempt_number = self.task_attempt_count(self.task_item) + 1
        self.task_item['attempts'] = attempt_number
        final_attempt = bool(
            not kwargs.get('correct') and attempt_number % attempt_limit == 0
        )
        if final_attempt:
            self.task_item['phase'] = 'remedial'
        return {
            'recorded': True,
            'message': '已判分',
            'attempt_number': attempt_number,
            'attempt_limit': attempt_limit,
            'final_attempt': final_attempt,
            'mastered_now': False,
            'remedial': False,
            'old_success_count': 0,
            'new_success_count': 0,
        }

    def daily_task_progress(self):
        return {'total': 1, 'completed': 0, 'remaining': 1}

    def review_state_payload(self, word):
        empty = {
            key: {
                'score': 0,
                'percent': 0,
                'attempts': 0,
                'correct': 0,
                'streak': 0,
                'available': key not in self.unavailable_exercise_types,
                'required': (
                    key in ('recognition', 'context', 'spelling')
                    and key not in self.unavailable_exercise_types
                ),
            }
            for key in ('recognition', 'context', 'spelling', 'listening')
        }
        return {
            'exercise_type': self.task_item['exercise_type'],
            'mastery': {'overall': 0, 'overall_percent': 0, 'by_type': empty},
            'scheduler': {},
            'memory_status': 'learning',
        }


def _semantic_source():
    return {
        'english': 'benefit',
        'chinese': 'n. 益处；好处',
        'level': '高中',
        'phonetic': '/benefit/',
        'pos': 'n',
        'context_sentence': 'Exercise brings many ____ to our health.',
        'context_answer': 'benefits',
        'context_cn': '锻炼给健康带来很多益处。',
        'source_hash': 'benefit-source',
    }


def _semantic_record():
    record, error = web.gaokao_questions.finalize_generated_questions(
        _semantic_source(),
        {
            'english': 'benefit',
            'recognition_distractors': ['负担', '挑战', '限制'],
            'recognition_explanation_zh': 'benefit 表示益处或好处。',
            'context_sentence': (
                'Regular exercise brings many benefits to our health by reducing '
                'stress and improving sleep through consistent daily movement and training.'
            ),
            'context_translation_zh': '规律锻炼通过减轻压力和改善睡眠给健康带来许多益处。',
            'context_distractors': ['burdens', 'limits', 'risks'],
            'context_explanation_zh': 'many 后接复数名词，语义需要“益处”。',
        },
    )
    assert error == ''
    return web.gaokao_questions._mark_independently_audited(record)


def _new_v2_entry(english='novel'):
    return {
        'english': english,
        'level': '高中',
        'phonetic': '/novl/',
        'senses': [{
            'pos': 'noun',
            'definition_zh': '小说',
            'example_en': f'The new {english} tells a moving story about friendship and courage.',
            'example_cn': '这部新小说讲述了一个关于友谊和勇气的感人故事。',
            'example_form': '',
        }],
        'gaokao_question': {
            'recognition_distractors': ['诗歌', '报纸', '字典'],
            'recognition_explanation_zh': 'novel 在此表示小说。',
            'context_sentence': (
                f'After years of research, she published a {english} about courage '
                'during difficult times for young readers around the world.'
            ),
            'context_translation_zh': '经过多年研究，她出版了一部关于困境中勇气的小说。',
            'context_distractors': ['poem', 'report', 'letter'],
            'context_explanation_zh': '出版及完整叙事语境限定此处需要小说。',
        },
    }


def _mock_student_session(monkeypatch, reciter):
    monkeypatch.setattr(web, 'verify_token', lambda token: 'alice')
    monkeypatch.setattr(
        web,
        'get_user',
        lambda username: {'password_hash': 'unused', 'enabled': True},
    )

    @contextmanager
    def session(username):
        yield reciter

    monkeypatch.setattr(web, 'user_reciter_session', session)


def _use_private_question_bank(monkeypatch, tmp_path):
    questions = web.gaokao_questions
    monkeypatch.setattr(questions, 'QUESTION_BANK_FILE', tmp_path / 'questions.json')
    monkeypatch.setattr(questions, 'QUESTION_BANK_LOCK_FILE', tmp_path / '.questions.lock')
    monkeypatch.setattr(questions, '_cache', None)
    monkeypatch.setattr(questions, '_cache_mtime_ns', -1)
    monkeypatch.setattr(web, '_current_gaokao_source', lambda key: _semantic_source() if key == 'benefit' else None)


@pytest.fixture
def client():
    web.app.config.update(TESTING=True)
    with web.app.test_client() as test_client:
        yield test_client


@pytest.fixture
def isolated_user_store(monkeypatch, tmp_path):
    import user_store

    monkeypatch.setattr(user_store, '_conn', None)
    monkeypatch.setattr(user_store, '_data_dir', None)
    monkeypatch.setattr(web, 'DATA_DIR', tmp_path)
    user_store.init_user_store(tmp_path)
    try:
        yield user_store
    finally:
        user_store.close_connection()


@pytest.fixture
def exam_environment(monkeypatch, tmp_path):
    monkeypatch.setattr(web, 'DATA_DIR', tmp_path)
    monkeypatch.setattr(web, 'verify_token', lambda token: token if token in ('alice', 'bob', 'alice_parent') else None)
    users = {
        'alice': {'enabled': True}, 'bob': {'enabled': True},
        'alice_parent': {'enabled': True, 'role': 'parent', 'child_username': 'alice'},
    }
    monkeypatch.setattr(web, 'get_user', users.get)
    monkeypatch.setattr(web, 'lookup_csv_word', lambda key: (
        {'english': 'apple', 'chinese': 'n. 苹果'} if key == 'apple' else None
    ))
    private_word = SimpleNamespace(english='look after', chinese='照顾')

    @contextmanager
    def reciter_session(username):
        yield SimpleNamespace(find_word=lambda key, **kwargs: private_word if key == 'look after' else None)

    monkeypatch.setattr(web, 'user_reciter_session', reciter_session)
    monkeypatch.setattr(web.gaokao_questions, 'get_question', lambda *args, **kwargs: None)
    return tmp_path


def test_exam_api_creates_named_paper_and_grades_without_learning_updates(client, exam_environment):
    headers = {'Authorization': 'Bearer alice'}
    response = client.post('/api/exam-preparation/papers', headers=headers, json={
        'name': '  期中考试  ', 'words': 'Apple，look after, apple',
    })
    assert response.status_code == 201
    created = response.get_json()
    assert created['duplicates_removed'] == 1
    assert created['paper']['name'] == '期中考试'
    assert created['paper']['word_count'] == 2
    paper_id = created['paper']['id']
    response = client.post(f'/api/exam-preparation/papers/{paper_id}/attempts', headers=headers, json={})
    assert response.status_code == 201
    attempt = response.get_json()['attempt']
    assert attempt['include_choices'] is False
    assert all(question['type'] == 'spelling' for question in attempt['questions'])
    answers = {question['id']: 'APPLE' if question['prompt'] == 'n. 苹果' else 'wrong' for question in attempt['questions']}
    response = client.post(f"/api/exam-preparation/attempts/{attempt['id']}/submit", headers=headers, json={'answers': answers})
    assert response.status_code == 200
    result = response.get_json()['result']
    assert (result['score'], result['correct_count'], result['wrong_count']) == (50, 1, 1)
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'][0]['last_score'] == 50
    assert not (exam_environment / 'alice' / 'learning.sqlite3').exists()


def test_exam_api_missing_words_do_not_save_partial_papers(client, exam_environment):
    headers = {'Authorization': 'Bearer alice'}
    response = client.post('/api/exam-preparation/papers', headers=headers, json={
        'name': '检查释义', 'words': 'apple,unknownword',
    })
    assert response.status_code == 400
    assert response.get_json()['missing_words'] == ['unknownword']
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'] == []


@pytest.mark.parametrize('body', [None, [], {'name': '', 'words': 'apple'}, {'name': 'a' * 81, 'words': 'apple'}, {'name': '测试', 'words': 123}])
def test_exam_api_rejects_invalid_creation(client, exam_environment, body):
    response = client.post('/api/exam-preparation/papers', headers={'Authorization': 'Bearer alice'}, json=body)
    assert response.status_code == 400


def test_exam_api_authentication_and_user_isolation(client, exam_environment):
    assert client.get('/api/exam-preparation/papers').status_code == 401
    alice = {'Authorization': 'Bearer alice'}
    bob = {'Authorization': 'Bearer bob'}
    paper = client.post('/api/exam-preparation/papers', headers=alice, json={'name': '私有', 'words': 'apple'}).get_json()['paper']
    attempt = client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=alice, json={}).get_json()['attempt']
    assert client.get('/api/exam-preparation/papers', headers=bob).get_json()['papers'] == []
    assert client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=bob, json={}).status_code == 404
    assert client.get(f"/api/exam-preparation/attempts/{attempt['id']}", headers=bob).status_code == 404
    assert client.post(f"/api/exam-preparation/attempts/{attempt['id']}/submit", headers=bob, json={'answers': {}}).status_code == 404


def test_parent_can_prepare_and_read_the_childs_submitted_paper_but_cannot_take_exam(client, exam_environment):
    parent = {'Authorization': 'Bearer alice_parent'}
    child = {'Authorization': 'Bearer alice'}
    paper = client.post('/api/exam-preparation/papers', headers=parent, json={'name': '家长准备', 'words': 'apple'}).get_json()['paper']
    assert client.get('/api/exam-preparation/papers', headers=child).get_json()['papers'][0]['id'] == paper['id']
    assert client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=parent, json={}).status_code == 403
    attempt = client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=child, json={}).get_json()['attempt']
    assert client.get(f"/api/exam-preparation/attempts/{attempt['id']}", headers=parent).status_code == 403
    assert client.post(f"/api/exam-preparation/attempts/{attempt['id']}/submit", headers=parent, json={'answers': {}}).status_code == 403
    paper_url = f"/api/exam-preparation/papers/{paper['id']}"
    latest = paper_url + '/latest-result'
    assert client.get(latest, headers=parent).status_code == 404
    submitted = client.post(f"/api/exam-preparation/attempts/{attempt['id']}/submit", headers=child, json={'answers': {}})
    assert submitted.status_code == 200
    result = submitted.get_json()['result']
    assert result['score'] == 0

    review = client.post(paper_url + '/mistake-reviews', headers=child, json={}).get_json()['attempt']
    assert client.post(f"/api/exam-preparation/attempts/{review['id']}/submit", headers=child,
                       json={'answers': {review['questions'][0]['id']: 'apple'}}).status_code == 200
    assert client.post(paper_url + '/attempts', headers=child, json={}).status_code == 201
    seen = client.get(latest, headers=parent)
    assert seen.get_json() == {'result': result}
    assert seen.cache_control.no_store
    assert client.get(latest).status_code == 401
    assert client.get(latest, headers={'Authorization': 'Bearer bob'}).status_code == 404
    assert not (exam_environment / 'alice_parent').exists()


def test_exam_api_choices_require_real_boolean(client, exam_environment):
    headers = {'Authorization': 'Bearer alice'}
    paper = client.post('/api/exam-preparation/papers', headers=headers, json={'name': '测试', 'words': 'apple'}).get_json()['paper']
    response = client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=headers, json={'include_choices': 'false'})
    assert response.status_code == 400
    response = client.post(f"/api/exam-preparation/papers/{paper['id']}/attempts", headers=headers, json={'include_choices': True})
    assert response.status_code == 201
    attempt = response.get_json()['attempt']
    assert attempt['include_choices'] is True
    assert attempt['choice_count'] == 0
    assert len(attempt['questions']) == 1


def test_exam_api_updates_existing_paper_and_preserves_failed_edit(client, exam_environment):
    headers = {'Authorization': 'Bearer alice'}
    paper = client.post('/api/exam-preparation/papers', headers=headers, json={'name': '原考卷', 'words': 'apple'}).get_json()['paper']
    url = f"/api/exam-preparation/papers/{paper['id']}"
    sentences = [{'chinese': '我喜欢苹果。', 'answers': ['I like apples.', 'I love apples.']}]
    response = client.put(url, headers=headers, json={'name': '修改后的考卷', 'words': 'apple,look after,apple', 'sentences': sentences})
    assert response.status_code == 200
    updated = response.get_json()['paper']
    assert updated['id'] == paper['id']
    assert (updated['word_count'], updated['sentence_count']) == (2, 1)
    assert updated['sentences'] == sentences
    assert response.get_json()['duplicates_removed'] == 1
    assert client.put(url, headers=headers, json={'name': '不能保存', 'words': 'unknown'}).status_code == 400
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'][0]['name'] == '修改后的考卷'
    assert client.put(url, headers=headers, json={'name': '保留句子', 'words': 'apple'}).status_code == 200
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'][0]['sentences'] == sentences
    assert client.put(url, headers=headers, json={'name': '删除句子', 'words': 'apple', 'sentences': []}).status_code == 200
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'][0]['sentence_count'] == 0


def test_exam_api_sentence_only_paper_can_be_edited_by_parent_and_taken_by_child(client, exam_environment):
    parent = {'Authorization': 'Bearer alice_parent'}
    child = {'Authorization': 'Bearer alice'}
    sentences = [{'chinese': '我喜欢苹果。', 'answers': ['I like apples.']}]
    response = client.post('/api/exam-preparation/papers', headers=parent, json={'name': '句子卷', 'sentences': sentences})
    assert response.status_code == 201
    paper = response.get_json()['paper']
    url = f"/api/exam-preparation/papers/{paper['id']}"
    sentences[0]['answers'].append('I love apples.')
    assert client.put(url, headers=parent, json={'name': '句子卷修改', 'words': '', 'sentences': sentences}).status_code == 200
    attempt = client.post(f'{url}/attempts', headers=child, json={}).get_json()['attempt']
    assert (attempt['word_count'], attempt['sentence_count']) == (0, 1)
    question = attempt['questions'][0]
    assert set(question) == {'id', 'type', 'prompt'}
    response = client.post(f"/api/exam-preparation/attempts/{attempt['id']}/submit", headers=child, json={'answers': {question['id']: ' i LOVE  apples！ '}})
    assert response.get_json()['result']['score'] == 100
    assert not (exam_environment / 'alice' / 'learning.sqlite3').exists()


def test_exam_api_edit_requires_authentication_and_ownership(client, exam_environment):
    headers = {'Authorization': 'Bearer alice'}
    body = {'name': '原考卷', 'words': 'apple'}
    paper = client.post('/api/exam-preparation/papers', headers=headers, json=body).get_json()['paper']
    url = f"/api/exam-preparation/papers/{paper['id']}"
    assert client.put(url, json=body).status_code == 401
    assert client.put(url, headers={'Authorization': 'Bearer bob'}, json=body).status_code == 404
    assert client.put('/api/exam-preparation/papers/missing', headers=headers, json=body).status_code == 404
    assert client.put(url, headers=headers, json=[]).status_code == 400
    response = client.put(url, headers=headers, json={'name': '不完整句子', 'words': 'apple', 'sentences': [{'chinese': '你好', 'answers': []}]})
    assert response.status_code == 400
    assert client.get('/api/exam-preparation/papers', headers=headers).get_json()['papers'][0]['name'] == '原考卷'


def test_password_reset_policy_reads_environment(monkeypatch) -> None:
    monkeypatch.setenv("PASSWORD_RESET_TTL_MINUTES", "45")
    monkeypatch.setenv("PASSWORD_RESET_COOLDOWN_SECONDS", "90")
    assert web._password_reset_policy() == (45, 90)


@pytest.mark.parametrize('include_gamification', [True, False])
def test_bootstrap_can_return_learning_without_waiting_for_rewards(client, monkeypatch, include_gamification):
    saved = []
    reciter = SimpleNamespace(
        mastered_words=[],
        get_today_learning_plan=lambda **kwargs: {'words': []},
        save_learning_data=lambda **kwargs: saved.append(True),
    )
    _mock_student_session(monkeypatch, reciter)
    monkeypatch.setattr(web, '_auth_session_payload', lambda login: {})
    monkeypatch.setattr(web, '_reliable_listening_available', lambda: False)
    monkeypatch.setattr(web, '_review_words_payload', lambda *args, **kwargs: {'words': [], 'count': 0})
    monkeypatch.setattr(web, '_summary_payload_from_reciter', lambda reciter: {'due_count': 0, 'stats': {}})
    monkeypatch.setattr(web, 'user_avatar_disk_path', lambda username: None)
    monkeypatch.setattr(web, 'get_user_plan', lambda username: 'free')
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: '')
    monkeypatch.setattr(web, '_article_ai_extract_enabled', lambda: False)
    calls = []

    def pk_stats(username):
        assert include_gamification, 'Fast bootstrap must not settle PK rewards'
        calls.append('pk')
        return 0, 0

    def profile(*args, **kwargs):
        assert include_gamification, 'Fast bootstrap must not load reward history'
        calls.append('profile')
        return {'level': 3}

    monkeypatch.setattr(web, '_pk_stats_for_gamification', pk_stats)
    monkeypatch.setattr(web.gamification_mod, 'public_profile', profile)
    url = '/api/bootstrap' + ('' if include_gamification else '?include_gamification=0')
    response = client.get(url, headers={'Authorization': 'Bearer student-token'})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload['review'] == {'words': [], 'count': 0}
    assert payload['summary']['due_count'] == 0
    assert payload['gamification'] == ({'level': 3} if include_gamification else None)
    assert calls == (['pk', 'profile'] if include_gamification else [])
    assert saved == [True]


def test_login_bootstrap_does_not_load_learning_or_rewards(client, monkeypatch):
    _mock_student_session(monkeypatch, None)

    def unexpected(*args, **kwargs):
        pytest.fail('Login metadata must not load learning data or award XP')

    monkeypatch.setattr(web, 'user_reciter_session', unexpected)
    monkeypatch.setattr(web, '_read_learning_counts', unexpected)
    monkeypatch.setattr(web.gamification_mod, 'public_profile', unexpected)
    monkeypatch.setattr(web, '_auth_session_payload', lambda login: {'login_username': login})
    monkeypatch.setattr(web, 'user_avatar_disk_path', lambda username: True)
    monkeypatch.setattr(web, 'get_user_plan', lambda username: 'paid')

    response = client.get(
        '/api/bootstrap?include_learning=0&include_gamification=0',
        headers={'Authorization': 'Bearer student-token'},
    )

    assert response.status_code == 200
    payload = response.get_json()
    assert payload['session']['login_username'] == 'alice'
    assert payload['avatar_url'] == '/api/user/avatar/alice'
    assert payload['plan'] == 'paid'
    assert payload['summary'] is payload['review'] is payload['gamification'] is None
    assert 'learning_load;' not in response.headers['Server-Timing']


def test_gamification_reads_counts_from_existing_sqlite_without_loading_history(client, monkeypatch, tmp_path):
    _mock_student_session(monkeypatch, None)
    monkeypatch.setattr(web, 'DATA_DIR', tmp_path)
    store = web.LearningSQLiteStore(tmp_path / 'alice' / 'learning.sqlite3', tmp_path / 'alice' / 'learning_data.json')
    store.save([], [{'english': 'apple'}], {'review_states': {'apple': {'history': [{}]}}})

    def unexpected(*args, **kwargs):
        pytest.fail('The profile should count mastered rows without decoding learning history')

    monkeypatch.setattr(web, 'user_reciter_session', unexpected)
    monkeypatch.setattr(web.LearningSQLiteStore, 'load', unexpected)
    monkeypatch.setattr(web, '_pk_stats_for_gamification', lambda username: (0, 0))
    monkeypatch.setattr(web.gamification_mod, 'public_profile', lambda *args, **kwargs: kwargs)

    response = client.get('/api/gamification', headers={'Authorization': 'Bearer student-token'})

    assert response.status_code == 200
    assert response.get_json()['mastered_words'] == 1


def test_rapidocr_image_to_string_joins_nonempty_lines(monkeypatch) -> None:
    class FakeRapidOCREngine:
        def __call__(self, image):
            assert image.shape == (8, 12, 3)
            return SimpleNamespace(txts=(" First line ", "", "Second line"))

    monkeypatch.setattr(web, "_get_rapidocr_engine", lambda: FakeRapidOCREngine())
    image = web.PILImage.new("RGB", (12, 8), "white")

    assert web._rapidocr_image_to_string(image) == "First line\nSecond line"


def test_recognize_ocr_image_prefers_rapidocr(monkeypatch) -> None:
    monkeypatch.setattr(web, "_rapidocr_image_to_string", lambda image: "Rapid text")
    monkeypatch.setattr(
        web,
        "_tesseract_image_to_string",
        lambda image: pytest.fail("Tesseract should not run when RapidOCR succeeds"),
    )

    assert web._recognize_ocr_image(object()) == ("Rapid text", "rapidocr")


def test_recognize_ocr_image_falls_back_to_tesseract(monkeypatch) -> None:
    monkeypatch.setattr(web, "_rapidocr_image_to_string", lambda image: None)
    monkeypatch.setattr(web, "pytesseract", object())
    monkeypatch.setattr(web, "_tesseract_image_to_string", lambda image: "Fallback text")

    assert web._recognize_ocr_image(object()) == ("Fallback text", "tesseract")


def test_english_only_ocr_text_removes_ipa_chinese_numbers_and_pos() -> None:
    raw = """33. personality /p3:sə'næləti/ n.
性格；个性
34. ability /ə'bɪləti/ n.
能力
35. easy–going /'i:zi 'gəʊɪŋ/ adj.
随和的
36. accept /ək'sept/ v.
接受；同意"""

    assert web._english_only_ocr_text(raw) == (
        "personality\nability\neasy-going\naccept"
    )


def test_english_only_ocr_text_keeps_readable_english_sentences() -> None:
    raw = "The student's easy-going nature helps in class.\n他很随和。\nI accept the offer."

    assert web._english_only_ocr_text(raw) == (
        "The student's easy-going nature helps in class\nI accept the offer"
    )


@pytest.mark.parametrize(
    ("english_only", "expected_text", "expected_enabled"),
    (
        ("1", "ability", True),
        ("0", "34. ability /ə/ n.\n能力", False),
    ),
)
def test_ocr_extract_applies_english_only_when_requested(
    client, monkeypatch, english_only, expected_text, expected_enabled,
) -> None:
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: {"enabled": True})
    monkeypatch.setattr(web, "_rate_allow", lambda *args: True)
    monkeypatch.setattr(web, "_ocr_stack_ready", lambda: True)
    monkeypatch.setattr(web, "_prepare_image_for_ocr", lambda stream: object())
    monkeypatch.setattr(
        web,
        "_recognize_ocr_image",
        lambda image: ("34. ability /ə/ n.\n能力", "rapidocr"),
    )

    response = client.post(
        "/api/wordbank/ocr-extract",
        data={
            "file": (BytesIO(b"image"), "words.png"),
            "english_only": english_only,
            "handwriting": "0",
        },
        headers={"Authorization": "Bearer test"},
    )

    assert response.status_code == 200
    assert response.get_json() == {
        "english_only": expected_enabled,
        "ocr_engine": "rapidocr",
        "raw_text": expected_text,
        "tokens": ["ability"],
        "handwriting": False,
        "enhancement_applied": False,
        "review_lines": [],
    }


def test_ocr_extract_defaults_to_offline_english_handwriting(client, monkeypatch):
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: {"enabled": True})
    monkeypatch.setattr(web, "_rate_allow", lambda *args: True)
    monkeypatch.setattr(web, "_ocr_stack_ready", lambda: True)
    monkeypatch.setattr(web, "_prepare_image_for_ocr", lambda stream: object())
    review = [{"text": "guide", "alternatives": [], "needs_review": False, "box": None}]
    monkeypatch.setattr(web, "_recognize_handwriting", lambda image: ("guide 指南", "rapidocr", review, True))
    monkeypatch.setattr(web, "_deepseek_chat", lambda *args, **kwargs: pytest.fail("OCR must stay offline"))
    response = client.post("/api/wordbank/ocr-extract", data={"file": (BytesIO(b"image"), "words.png")},
                           headers={"Authorization": "Bearer test"})
    assert response.status_code == 200
    assert response.json["english_only"] is True
    assert response.json["handwriting"] is True
    assert response.json["raw_text"] == "guide"
    assert response.json["review_lines"] == review


def test_handwriting_keeps_original_when_enhancement_fails(monkeypatch):
    monkeypatch.setattr(web, "_rapidocr_image_to_lines", lambda image: [
        {"text": "guide 指南", "score": .95, "box": None},
    ])
    monkeypatch.setattr(web.ocr_import, "enhanced_image", lambda *args: (_ for _ in ()).throw(ValueError("bad crop")))
    monkeypatch.setattr(web.ocr_import, "bundled_vocabulary", lambda root: {"guide": "指南"})
    monkeypatch.setattr(web, "merge_wordbank_rows_for_search", lambda: ([], set()))
    text, engine, review, enhanced = web._recognize_handwriting(object())
    assert (text, engine, enhanced) == ("guide", "rapidocr", False)
    assert review[0]["text"] == "guide"


def test_handwriting_falls_back_when_rapidocr_unavailable(monkeypatch):
    monkeypatch.setattr(web, "_rapidocr_image_to_lines", lambda image: None)
    monkeypatch.setattr(web, "_recognize_ocr_image", lambda image: ("fallback", "tesseract"))
    assert web._recognize_handwriting(object()) == ("fallback", "tesseract", [], False)


def test_rapidocr_missing_local_models_never_initializes_downloader(monkeypatch, tmp_path):
    fake = SimpleNamespace(__file__=str(tmp_path / "__init__.py"), EngineType=object(),
                           RapidOCR=lambda **kwargs: pytest.fail("Missing models must not trigger initialization/download"))
    monkeypatch.setitem(sys.modules, "rapidocr", fake)
    monkeypatch.setitem(sys.modules, "onnxruntime", SimpleNamespace(disable_telemetry_events=lambda: None))
    monkeypatch.setattr(web, "_rapidocr_load_attempted", False)
    monkeypatch.setattr(web, "_rapidocr_engine", None)
    monkeypatch.setattr(web, "_rapidocr_load_error", "")
    assert web._get_rapidocr_engine() is None
    assert "本地 OCR 模型缺失" in web._rapidocr_load_error


def test_smtp_from_email_accepts_display_name(monkeypatch) -> None:
    monkeypatch.setenv("SMTP_HOST", "smtp.example.com")
    monkeypatch.setenv("SMTP_PORT", "465")
    monkeypatch.setenv("SMTP_TIMEOUT", "15")
    monkeypatch.setenv("SMTP_FROM_EMAIL", "English Reciter <sender@example.com>")
    monkeypatch.delenv("SMTP_FROM_NAME", raising=False)
    config = web._smtp_config()
    assert config["from_email"] == "sender@example.com"
    assert config["from_name"] == "English Reciter"


def test_forgot_password_applies_ttl_and_cooldown(client, monkeypatch) -> None:
    monkeypatch.setattr(web, "_rate_allow", lambda *args: True)
    monkeypatch.setattr(web, "_smtp_config", lambda: {})
    monkeypatch.setattr(web, "_password_reset_policy", lambda: (30, 60))
    monkeypatch.setattr(
        web,
        "get_user",
        lambda username: {"email": "alice@example.com", "enabled": True} if username == 'alice' else None,
    )
    monkeypatch.setattr(web, "get_email_owner", lambda email, **kwargs: 'alice')
    claims = []
    monkeypatch.setattr(
        web,
        "create_session_if_absent",
        lambda kind, principal, ttl: claims.append((kind, principal, ttl)) or "cooldown",
    )
    monkeypatch.setattr(web, "revoke_principal", lambda *args: None)
    reset_sessions = []
    monkeypatch.setattr(
        web,
        "_db_create_auth_session",
        lambda kind, principal, ttl: reset_sessions.append((kind, principal, ttl)) or "reset",
    )
    sent = []
    monkeypatch.setattr(
        web,
        "_send_password_reset_email",
        lambda email, url, minutes: sent.append((email, url, minutes)),
    )

    response = client.post(
        "/api/auth/forgot-password",
        json={"email": "alice@example.com"},
    )

    assert response.status_code == 200
    assert claims[0][0] == web.SESSION_KIND_PASSWORD_RESET_COOLDOWN
    assert claims[0][1] == "alice"
    assert claims[0][2].total_seconds() == 60
    assert reset_sessions[0][2].total_seconds() == 30 * 60
    assert sent[0][0] == "alice@example.com"
    assert sent[0][2] == 30


def test_static_assets_use_public_cache_headers(client) -> None:
    response = client.get("/static/css/style.css")
    assert response.status_code == 200
    cache_control = response.headers.get("Cache-Control", "")
    assert "public" in cache_control
    assert "max-age=31536000" in cache_control
    assert "immutable" in cache_control
    assert "no-cache" not in cache_control


def test_semantic_choices_expose_keyboard_shortcuts(client) -> None:
    html_response = client.get("/")
    js_response = client.get("/static/js/app.js")
    css_response = client.get("/static/css/style.css")

    assert html_response.status_code == 200
    assert js_response.status_code == 200
    assert css_response.status_code == 200
    html = html_response.get_data(as_text=True)
    javascript = js_response.get_data(as_text=True)
    stylesheet = css_response.get_data(as_text=True)
    assert "handleSemanticQuestionKeydown" in javascript
    assert "aria-keyshortcuts" in javascript
    assert 'id="new-word-study-start"' in html
    assert 'aria-keyshortcuts="Enter"' in html
    assert "newWordStudy?.hidden === false" in javascript
    assert "newWordStudyStart.click()" in javascript
    assert "actionableTarget !== newWordStudyStart" in javascript
    assert "['ArrowLeft', 'ArrowUp', 'ArrowRight', 'ArrowDown']" in javascript
    assert "event.key === 'Enter'" in javascript
    assert "event.code === 'Space'" in javascript
    assert "finishPendingReviewAdvance" in javascript
    assert "reviewFeedbackDelayMs" in javascript
    assert "REVIEW_NUMBER_DIRECT_SUBMIT_STORAGE_KEY" in javascript
    assert "word._eliminatedOptionIds" in javascript
    assert "enabledButtons = buttons.filter" in javascript
    assert "setReviewSubmitButtonState('next')" in javascript
    assert 'id="review-number-direct-submit"' in html
    assert "数字即提交" in html
    assert 'id="import-ocr-english-only"' in html
    assert "仅提取英文" in html
    assert "fd.append('english_only', englishOnly ? '1' : '0')" in javascript
    assert "function reviewWordHasNoLearningAttempt(word)" in javascript
    assert "function reviewQueueEndpoint(path)" in javascript
    assert "/bootstrap?include_learning=0&include_gamification=0" in javascript
    assert "reviewQueueEndpoint('/words/review')" in javascript
    assert "word?.mastery?.by_type" in javascript
    assert "Number(word?.review_count)" in javascript
    assert "Number(word?.success_count)" in javascript
    assert "newWordsFirst && reviewWordHasNoLearningAttempt(word)" in javascript
    assert "newWordsFirst && word?.task_imported_today" not in javascript
    assert "partitionRestoredReviewWords" in javascript
    assert "wrongWordsOrder = restored.remedialWords.map" in javascript
    assert "REVIEW_MANUAL_SPELLING_MESSAGE" in javascript
    assert "insertFromPaste" in javascript
    assert "typedCharCount" in javascript
    assert "rejectAssistedUnderlineInput" in javascript
    assert "blockGuardedReviewCopy" in javascript
    assert "-webkit-user-select: none" in stylesheet
    assert "#new-word-study-english" in stylesheet
    manifest = json.loads(client.get('/static/asset-manifest.json').get_data(as_text=True))['assets']
    assert manifest['/static/css/style.css']['url'] in html
    assert manifest['/static/js/app.js']['url'] in html
    assert ".import-ocr-english-only" in stylesheet
    assert ".semantic-option-shortcut" in stylesheet
    assert ".semantic-option-status" in stylesheet
    assert ".semantic-option:focus-visible" in stylesheet
    assert "flex: 1 1 100%" in stylesheet


def test_review_endpoint_forwards_new_words_first_preference(client, monkeypatch) -> None:
    class ReviewPlanReciter:
        def __init__(self) -> None:
            self.received_new_words_first = None

        def get_today_learning_plan(self, **kwargs):
            self.received_new_words_first = kwargs.get('new_words_first')
            return {'words': [], 'items': [], 'plan': {'task_id': 'task-1'}}

        def save_learning_data(self, backup=False) -> None:
            return None

    reciter = ReviewPlanReciter()
    _mock_student_session(monkeypatch, reciter)
    summary = {'due_count': 17, 'stats': {'mastered_words': 5}}
    monkeypatch.setattr(web, '_summary_payload_from_reciter', lambda reciter: summary)

    response = client.get(
        '/api/words/review?new_words_first=1',
        headers={'Authorization': 'Bearer test'},
    )

    assert response.status_code == 200
    assert reciter.received_new_words_first is True
    assert response.get_json()['summary'] == summary


def test_leaderboard_podium_exposes_avatar_reward_dialog(client) -> None:
    html_response = client.get("/")
    js_response = client.get("/static/js/app.js")
    css_response = client.get("/static/css/style.css")

    assert html_response.status_code == 200
    assert js_response.status_code == 200
    assert css_response.status_code == 200
    html = html_response.get_data(as_text=True)
    javascript = js_response.get_data(as_text=True)
    stylesheet = css_response.get_data(as_text=True)
    assert 'id="avatar-view-leaderboard-details"' in html
    assert 'id="avatar-view-reward-xp"' in html
    assert "openLeaderboardAvatarModal" in javascript
    assert 'data-lb-podium-index="${i}"' in javascript
    assert "leaderboard-podium-audience" in javascript
    assert "podiumUsernames" in javascript
    assert "Number(entry.rank) > 3" in javascript
    assert ".slice(0, 12)" in javascript
    assert "audienceFaces" in javascript
    assert "audienceSlots" in javascript
    assert "{ x: 32.432, row: 'back' }" in javascript
    assert "{ x: 67.568, row: 'back' }" in javascript
    assert "lb-audience-person" in javascript
    assert "lb-audience-torso" in javascript
    assert "lb-podium-celebration" in javascript
    assert "lb-podium-confetti-piece" in javascript
    assert 'viewBox="698 225 107 68"' in javascript
    assert 'd="M704 274l9-31 24 21 18-33 15 36 28-17-5 35z"' in javascript
    assert "lb-audience-side--left" not in javascript
    assert "cameraHtml('right')" not in javascript
    assert "leaderboard-podium-stage" in stylesheet
    assert ".lb-audience-avatar" in stylesheet
    assert ".lb-audience-person.is-back" in stylesheet
    assert ".lb-audience-torso" in stylesheet
    assert ".lb-audience-collar" in stylesheet
    assert ".lb-podium-celebration" in stylesheet
    assert "--lb-audience-shirt" in stylesheet
    assert "@media (max-width: 900px)" in stylesheet
    assert ".leaderboard-podium-entry.rank-1" in stylesheet
    assert ".avatar-view-modal.is-leaderboard-view" in stylesheet


def test_review_flow_exposes_thirty_word_section_breaks(client) -> None:
    html_response = client.get("/")
    js_response = client.get("/static/js/app.js")
    css_response = client.get("/static/css/style.css")

    assert html_response.status_code == 200
    assert js_response.status_code == 200
    assert css_response.status_code == 200
    html = html_response.get_data(as_text=True)
    javascript = js_response.get_data(as_text=True)
    stylesheet = css_response.get_data(as_text=True)
    assert "const REVIEW_SECTION_SIZE = 30" in javascript
    assert "showReviewSectionBreak" in javascript
    assert "continueReviewSection" in javascript
    assert "if (!showReviewSectionBreak()) void showCurrentWord()" in javascript
    assert 'id="review-section-break"' in html
    assert 'id="review-section-continue"' in html
    assert 'id="review-section-progress"' in html
    assert 'id="review-section-wrong-now"' in html
    assert 'id="wrong-words-review-now"' in html
    assert '<dd id="review-section-break-words">30</dd>' in html
    assert "阶段小结" in html
    assert "startImmediateWrongReview" in javascript
    assert "finishImmediateWrongReview" in javascript
    assert "prepareRemedialStudyWord" in javascript
    assert "countedResponse && !isWrongReviewAttempt" in javascript
    assert "先看词，再拼写（不计答对率）" in javascript
    assert ".review-section-break-metrics" in stylesheet
    assert ".wrong-words-review-now" in stylesheet


def test_remedial_practice_can_override_semantic_task_with_spelling(
    client,
    monkeypatch,
) -> None:
    reciter = _SemanticReciter('context')
    reciter.task_item['phase'] = 'remedial'
    reciter.task_item['attempts'] = 2
    _mock_student_session(monkeypatch, reciter)

    response = client.post(
        '/api/words/practice',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'benefit',
            'answer': 'incorrect',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'spelling',
            'remedial': True,
            'review_event_id': 'remedial-spelling-event',
        },
    )

    assert response.status_code == 200
    assert response.get_json()['exercise_type'] == 'spelling'
    assert reciter.last_apply['exercise_type'] == 'spelling'
    assert reciter.last_apply['remedial'] is True


def test_mastery_ui_marks_missing_optional_questions_as_unavailable(client) -> None:
    html = client.get("/").get_data(as_text=True)
    javascript = client.get("/static/js/app.js").get_data(as_text=True)
    stylesheet = client.get("/static/css/style.css").get_data(as_text=True)

    assert "dimension?.available === false" in javascript
    assert "percent === null ? '未提供'" in javascript
    assert "renderReviewMasteryDimension(word, 'recognition', '识义')" in javascript
    assert 'class="word-progress word-progress-legacy"' in html
    assert 'class="review-word-identity"' in html
    assert 'class="word-progress-dimension is-unavailable"' in javascript
    assert 'class="word-progress-overall-track"' in javascript
    assert ".word-progress-mastery" in stylesheet
    assert ".word-progress-dimensions" in stylesheet
    assert ".review-word-row > .word-progress" in stylesheet
    assert "column-gap: clamp(40px, 5vw, 72px)" in stylesheet


def test_logout_waits_for_review_submission_before_revoking_session(client) -> None:
    javascript = client.get("/static/js/app.js").get_data(as_text=True)

    assert "let activeReviewSubmissionPromise = null" in javascript
    assert "saved = await activeReviewSubmissionPromise" in javascript
    assert "saved = await submitAnswer()" in javascript
    assert "if (!saved || pendingReviewSubmission)" in javascript
    assert javascript.index("saved = await activeReviewSubmissionPromise") < javascript.index(
        "clearAccountSession()", javascript.index("async function logout()")
    )
    assert "if (logoutBtn && token)" not in javascript
    assert "logoutBtn.disabled = false" in javascript
    assert "logoutBtn.textContent = originalLabel" in javascript
    assert "async function submitAnswerRequest()" in javascript


def test_summary_payload_exposes_today_progress_and_memory_status_counts() -> None:
    pending = SimpleNamespace(english='pending', review_count=2)
    stable = SimpleNamespace(english='stable')
    reinforcement = SimpleNamespace(english='reinforcement')

    class SummaryReciter:
        all_words = [pending]
        mastered_words = [stable, reinforcement]
        current_review_round = 0
        learning_state_v2 = {
            'review_states': {
                'stable': {'memory_status': 'stable'},
                'reinforcement': {'memory_status': 'reinforcement'},
            },
        }

        @staticmethod
        def word_state_key(word):
            return word.english

        @staticmethod
        def count_due_words():
            return 3

        @staticmethod
        def daily_task_progress():
            return {'total': 10, 'completed': 4, 'remaining': 6}

    payload = web._summary_payload_from_reciter(SummaryReciter())
    stats = payload['stats']

    assert stats['mastered_words'] == 2
    assert stats['mastered_stable'] == 1
    assert stats['mastered_reinforcement'] == 1
    assert stats['today_task'] == {
        'total': 10,
        'completed': 4,
        'remaining': 6,
        'estimated_minutes': 4,
    }


def test_practice_requires_review_event_id(client, monkeypatch) -> None:
    user = {"password_hash": "unused", "enabled": True}
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: user)

    response = client.post(
        "/api/words/practice",
        headers={"Authorization": "Bearer test"},
        json={
            "word_id": "example",
            "answer": "example",
            "bonus_practice": True,
        },
    )

    assert response.status_code == 400
    assert "事件标识" in response.get_json()["error"]


def test_practice_does_not_treat_string_false_as_bonus(client, monkeypatch) -> None:
    user = {"password_hash": "unused", "enabled": True}
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: user)

    response = client.post(
        "/api/words/practice",
        headers={"Authorization": "Bearer test"},
        json={
            "word_id": "example",
            "answer": "example",
            "bonus_practice": "false",
            "review_event_id": "strict-boolean-event",
        },
    )

    assert response.status_code == 409
    assert "今日任务" in response.get_json()["error"]


def test_bonus_practice_requires_server_session(client, monkeypatch) -> None:
    user = {"password_hash": "unused", "enabled": True}
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: user)

    response = client.post(
        "/api/words/practice",
        headers={"Authorization": "Bearer test"},
        json={
            "word_id": "example",
            "answer": "example",
            "bonus_practice": True,
            "review_event_id": "unique-event",
        },
    )

    assert response.status_code == 409
    assert "加练会话" in response.get_json()["error"]


@pytest.fixture
def bonus_reciter(monkeypatch, tmp_path):
    config = web.Config(str(tmp_path / 'config.json'))
    config.DATA_FILE = str(tmp_path / 'learning_data.json')
    config.EXAMPLE_DB = str(tmp_path / 'word_examples.json')
    config.BACKUP_ENABLED = False
    config.TTS_ENABLED = False
    reciter = web.WordReciter(config)
    reciter.all_words = [
        Word(f'word-{i}', 'test', success_count=2,
             next_review_date=reciter.today + timedelta(days=7))
        for i in range(12)
    ]
    _mock_student_session(monkeypatch, reciter)
    monkeypatch.setattr(web, 'DATA_DIR', tmp_path)
    monkeypatch.setattr(web, 'lookup_csv_word', lambda word: None)
    monkeypatch.setattr(web, '_pk_stats_for_gamification', lambda username: (0, 0))
    state = web.gamification_mod.default_state()
    state['streak_correct_by_day'][web.china_today().isoformat()] = (
        web.gamification_mod.CHECKIN_MIN_CORRECT
    )
    web.gamification_mod.save_state(tmp_path, 'alice', state)
    return reciter


def test_bonus_review_issues_ten_words(client, bonus_reciter) -> None:
    response = client.get('/api/words/extra-review', headers={'Authorization': 'Bearer test'})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload['count'] == 10
    assert len({word['english'] for word in payload['words']}) == 10
    assert all(word['bonus_session_id'] == payload['bonus_session_id'] for word in payload['words'])


@pytest.mark.parametrize('remedial', [False, True])
def test_bonus_review_rewards_completed_round_once(
    client, bonus_reciter, monkeypatch, tmp_path, remedial,
) -> None:
    headers = {'Authorization': 'Bearer test'}
    issued = client.get('/api/words/extra-review', headers=headers).get_json()
    requests = [
        {
            'word_id': word['english'],
            'answer': word['english'],
            'bonus_practice': True,
            'bonus_session_id': issued['bonus_session_id'],
            'review_event_id': f'bonus-{i}',
            'bonus_session_completed': True,
        }
        for i, word in enumerate(issued['words'])
    ]
    for body in requests[:9]:
        response = client.post('/api/words/practice', headers=headers, json=body)
        assert response.status_code == 200
        assert response.get_json()['gamification']['xp_gained'] == 0
    incorrect = {**requests[-1], 'answer': 'incorrect', 'review_event_id': 'bonus-incorrect'}
    response = client.post('/api/words/practice', headers=headers, json=incorrect)
    assert response.status_code == 200
    assert response.get_json()['correct'] is False
    assert 'gamification' not in response.get_json()
    last_request = {**requests[-1], 'remedial': remedial, 'attempt_number': 2}
    completed = client.post('/api/words/practice', headers=headers, json=last_request)
    assert completed.status_code == 200
    assert 'practice_pk;dur=' in completed.headers['Server-Timing']
    assert 'practice_reward;dur=' in completed.headers['Server-Timing']
    reward = completed.get_json()['gamification']
    assert reward['xp_gained'] == 1
    assert reward['answer_xp_gained'] == 1
    assert reward['lifetime_xp'] == reward['xp_balance'] == 1
    reloaded = web.WordReciter(bonus_reciter.config)
    _mock_student_session(monkeypatch, reloaded)
    replay = client.post('/api/words/practice', headers=headers, json=last_request)
    assert replay.status_code == 200
    assert replay.get_json()['gamification'] == reward
    earlier = client.post('/api/words/practice', headers=headers, json=requests[0])
    assert earlier.status_code == 200
    assert earlier.get_json()['gamification']['xp_gained'] == 0
    extra = {**last_request, 'review_event_id': 'bonus-extra'}
    assert client.post('/api/words/practice', headers=headers, json=extra).status_code == 409
    state = web.gamification_mod.load_state(tmp_path, 'alice')
    assert state['lifetime_xp'] == state['xp_balance'] == 1
    assert state['total_correct'] == 10
    for word in reloaded.all_words:
        assert word.success_count == 2
        assert word.next_review_date == reloaded.today + timedelta(days=7)

    second_round = client.get('/api/words/extra-review', headers=headers).get_json()
    assert second_round['bonus_session_id'] != issued['bonus_session_id']
    for i, word in enumerate(second_round['words']):
        response = client.post('/api/words/practice', headers=headers, json={
            'word_id': word['english'],
            'answer': word['english'],
            'bonus_practice': True,
            'bonus_session_id': second_round['bonus_session_id'],
            'review_event_id': f'second-bonus-{i}',
        })
        assert response.status_code == 200
        assert response.get_json()['gamification']['xp_gained'] == (1 if i == 9 else 0)
    state = web.gamification_mod.load_state(tmp_path, 'alice')
    assert state['lifetime_xp'] == state['xp_balance'] == 2
    assert state['total_correct'] == 20
    assert client.post('/api/words/practice', headers=headers, json=last_request).status_code == 409


def test_bonus_review_short_round_has_no_xp(client, bonus_reciter, tmp_path) -> None:
    bonus_reciter.all_words = bonus_reciter.all_words[:9]
    headers = {'Authorization': 'Bearer test'}
    issued = client.get('/api/words/extra-review', headers=headers).get_json()
    assert issued['count'] == 9
    for i, word in enumerate(issued['words']):
        response = client.post('/api/words/practice', headers=headers, json={
            'word_id': word['english'],
            'answer': word['english'],
            'bonus_practice': True,
            'bonus_session_id': issued['bonus_session_id'],
            'review_event_id': f'short-bonus-{i}',
        })
        assert response.status_code == 200
        assert response.get_json()['gamification']['xp_gained'] == 0
    assert web.gamification_mod.load_state(tmp_path, 'alice')['lifetime_xp'] == 0


def test_bonus_review_ui_uses_ten_words_and_completion_reward(client) -> None:
    html = client.get('/').get_data(as_text=True)
    javascript = client.get('/static/js/app.js').get_data(as_text=True)
    assert '随机加练 10 词' in html
    assert '完成 10 个词获得 1 XP' in html
    assert '随机加练 10 个词' in javascript
    assert '随机加练 5' not in html + javascript
    assert '获得 ${formatNumber(sessionBonusPracticeXp)} XP' in javascript


def test_review_payload_redacts_semantic_answers(monkeypatch, tmp_path) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    record = _semantic_record()
    web.gaokao_questions.persist_generation_result({'benefit': record}, {})
    reciter = _SemanticReciter('context')
    reciter.task_item['calibration_reason'] = 'legacy'
    task = {
        'items': [reciter.task_item],
        'plan': {'task_id': 'task-1'},
    }
    monkeypatch.setattr(web, 'lookup_csv_word', lambda word: None)

    payload = web._review_words_payload(reciter, [reciter.word], task)

    item = payload['words'][0]
    assert item['english'] == 'question:item-1'
    assert item['chinese'] == ''
    assert item['examples'] == []
    assert 'answer_option_id' not in item['question']
    assert 'translation_zh' not in item['question']
    assert item['task_calibration'] == 'legacy'
    assert reciter.task_item['question_id'] == record['context']['question_id']


def test_new_word_payload_includes_study_preview_before_semantic_question(
    monkeypatch,
    tmp_path,
) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    web.gaokao_questions.persist_generation_result({'benefit': _semantic_record()}, {})
    reciter = _SemanticReciter('recognition')
    reciter.task_item['reason'] = 'new'
    reciter.task_item['imported_today'] = True
    task = {
        'items': [reciter.task_item],
        'plan': {'task_id': 'task-1'},
    }
    monkeypatch.setattr(web, 'lookup_csv_word', lambda word: None)

    payload = web._review_words_payload(reciter, [reciter.word], task)
    word = payload['words'][0]

    assert word['chinese'] == ''
    assert word['examples'] == []
    assert word['study']['english'] == 'benefit'
    assert word['study']['chinese'] == 'n. 益处；好处'
    assert word['study']['examples'][0]['en'] == 'Exercise brings many benefits.'
    assert word['task_imported_today'] is True


@pytest.mark.parametrize('exercise,slot,expected', [
    ('spelling', '1', '1'),
    ('spelling', '2', '2'),
    ('context', '2', '2'),
    ('listening', '1', '1'),
])
def test_review_illustration_follows_active_sense_and_stays_out_of_other_questions(
    monkeypatch, exercise, slot, expected,
):
    import word_images

    reciter = _SemanticReciter(exercise)
    reciter.word.english = 'bank'
    reciter.task_item.update(word_key='bank', reason='new')
    definitions = {'1': '银行', '2': '河岸'}
    entry = {'english': 'bank', 'senses': [
        {'pos': 'noun', 'definition_zh': text} for text in definitions.values()
    ]}
    monkeypatch.setattr(web.wordbank_v2, 'load_words_v2_by_key', lambda: {'bank': entry})
    monkeypatch.setattr(web, '_pick_example_slot_key', lambda row, english: slot)
    monkeypatch.setattr(web, 'lookup_csv_word', lambda english: {
        'english': 'bank', 'chinese': 'n. 银行；n. 河岸', 'example1': 'bank example one',
        'example2': 'bank example two',
    })
    monkeypatch.setattr(web.gaokao_questions, 'get_question', lambda *args, **kwargs: None)
    monkeypatch.setattr(word_images, '_index', lambda: {'bank': {
        f'n. {text}': {'file': key * 24 + '.webp', 'alt': text}
        for key, text in definitions.items()
    }})

    item = web._review_words_payload(reciter, [reciter.word], {'items': [reciter.task_item]})['words'][0]
    illustration = {'src': word_images.ASSET_URL + expected * 24 + '.webp', 'alt': definitions[expected]}
    assert item['study']['chinese'] == f'n. {definitions[expected]}'
    assert item['study']['illustration'] == illustration
    if exercise == 'spelling':
        assert item['illustration'] == illustration
    else:
        assert 'illustration' not in item
    assert word_images.find_word_image('bank', 'n. 储备') is None


def test_remedial_semantic_payload_keeps_study_preview(monkeypatch) -> None:
    reciter = _SemanticReciter('context')
    reciter.task_item.update({'phase': 'remedial', 'attempts': 2, 'reason': 'due'})
    task = {
        'items': [reciter.task_item],
        'plan': {'task_id': 'task-1'},
    }
    monkeypatch.setattr(web, 'lookup_csv_word', lambda word: None)

    payload = web._review_words_payload(reciter, [reciter.word], task)
    word = payload['words'][0]

    assert word['task_remedial'] is True
    assert word['study']['english'] == 'benefit'
    assert word['study']['chinese'] == 'n. 益处；好处'
    assert word['chinese'] == ''


def test_question_endpoint_returns_approved_question_without_runtime_generation(
    client,
    monkeypatch,
    tmp_path,
) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    record = _semantic_record()
    web.gaokao_questions.persist_generation_result({'benefit': record}, {})
    reciter = _SemanticReciter('context')
    _mock_student_session(monkeypatch, reciter)
    response = client.post(
        '/api/words/question',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'question:item-1',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'context',
        },
    )

    assert response.status_code == 200
    body = response.get_json()
    assert body['generated'] is False
    assert body['fallback'] is False
    assert 'answer_option_id' not in body['question']
    assert 'translation_zh' not in body['question']
    assert reciter.task_item['question_id'] == body['question']['question_id']
    assert reciter.saved == 1


def test_question_endpoint_falls_back_to_spelling_when_generation_fails(
    client,
    monkeypatch,
    tmp_path,
) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    reciter = _SemanticReciter('recognition')
    _mock_student_session(monkeypatch, reciter)
    monkeypatch.setattr(
        web,
        '_deepseek_chat',
        lambda *args, **kwargs: pytest.fail('student request must not call AI'),
    )
    monkeypatch.setattr(web, 'lookup_csv_word', lambda word: None)

    response = client.post(
        '/api/words/question',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'benefit',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'recognition',
        },
    )

    assert response.status_code == 200
    body = response.get_json()
    assert body['fallback'] is True
    assert body['exercise_type'] == 'spelling'
    assert body['word']['english'] == 'benefit'
    assert body['message'] == '选择题尚未生成或不可用，已自动切换为拼写练习'
    assert body['word']['mastery']['by_type']['recognition']['available'] is False
    assert reciter.task_item['question_fallback_reason'] == 'question_not_approved'
    assert reciter.task_item['exercise_type'] == 'spelling'
    assert reciter.unavailable_exercise_types == {'recognition'}
    assert reciter.saved == 1


def test_practice_scores_semantic_option_server_side(client, monkeypatch, tmp_path) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    record = _semantic_record()
    web.gaokao_questions.persist_generation_result({'benefit': record}, {})
    reciter = _SemanticReciter('context')
    reciter.task_item['question_id'] = record['context']['question_id']
    _mock_student_session(monkeypatch, reciter)
    wrong_option = next(
        option['id']
        for option in record['context']['options']
        if option['id'] != record['context']['answer_option_id']
    )

    response = client.post(
        '/api/words/practice',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'question:item-1',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'context',
            'question_id': record['context']['question_id'],
            'selected_option_id': wrong_option,
            'review_event_id': 'semantic-event-1',
        },
    )

    assert response.status_code == 200
    body = response.get_json()
    assert body['correct'] is False
    assert body['message'] == '答案不正确'
    assert body['attempt_number'] == 1
    assert body['attempt_limit'] == 2
    assert body['final_attempt'] is False
    assert 'answer_feedback' not in body
    assert reciter.last_apply['exercise_type'] == 'context'
    assert len(reciter.last_apply['submission_fingerprint']) == 64

    second_response = client.post(
        '/api/words/practice',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'question:item-1',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'context',
            'question_id': record['context']['question_id'],
            'selected_option_id': wrong_option,
            'review_event_id': 'semantic-event-2',
        },
    )

    assert second_response.status_code == 200
    second_body = second_response.get_json()
    assert second_body['correct'] is False
    assert second_body['attempt_number'] == 2
    assert second_body['attempt_limit'] == 2
    assert second_body['final_attempt'] is True
    assert second_body['task_remedial'] is True
    assert second_body['answer_feedback']['correct_option_id'] == record['context']['answer_option_id']
    assert second_body['answer_feedback']['translation_zh']


def test_practice_rejects_question_id_from_another_version(
    client,
    monkeypatch,
    tmp_path,
) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    record = _semantic_record()
    web.gaokao_questions.persist_generation_result({'benefit': record}, {})
    reciter = _SemanticReciter('context')
    reciter.task_item['question_id'] = record['context']['question_id']
    _mock_student_session(monkeypatch, reciter)

    response = client.post(
        '/api/words/practice',
        headers={'Authorization': 'Bearer test'},
        json={
            'word_id': 'question:item-1',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'context',
            'question_id': 'benefit:context:v999',
            'selected_option_id': 'o1',
            'review_event_id': 'semantic-event-tampered',
        },
    )

    assert response.status_code == 409
    assert '题目版本' in response.get_json()['error']
    assert reciter.last_apply is None


def _mock_parent_session(monkeypatch) -> None:
    users = {
        "alice_parent": {
            "password_hash": "unused",
            "enabled": True,
            "role": "parent",
            "child_username": "alice",
        },
        "alice": {
            "password_hash": "unused",
            "enabled": True,
        },
    }
    monkeypatch.setattr(web, "verify_token", lambda token: "alice_parent")
    monkeypatch.setattr(web, "get_user", lambda username: users.get(username))


def test_parent_adds_new_words_only_to_the_linked_students_pending_list(client, monkeypatch, tmp_path):
    users = {
        'alice': {'enabled': True}, 'bob': {'enabled': True},
        'alice_parent': {'enabled': True, 'role': 'parent', 'child_username': 'alice'},
    }
    monkeypatch.setattr(web, 'DATA_DIR', tmp_path)
    monkeypatch.setattr(web, 'get_user', users.get)
    monkeypatch.setattr(web, 'verify_token', lambda token: token if token in users else None)
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web, 'lookup_csv_word', lambda *args: None)
    parent = {'Authorization': 'Bearer alice_parent'}
    phrase = {'english': 'make time for', 'chinese': '为……腾出时间', 'success_count': 5, 'review_count': 10}
    assert client.post('/api/words/import-json', headers=parent, json=[phrase]).get_json()['added'] == 1
    assert client.post('/api/words/import-json', headers=parent, json=[phrase]).get_json()['skipped_duplicate'] == 1
    pending = client.get('/api/words/status', headers={'Authorization': 'Bearer alice'}).get_json()['words']
    assert [(word['english'], word['chinese'], word['success_count'], word['review_count']) for word in pending] == [
        ('make time for', '为……腾出时间', 0, 0),
    ]
    assert not client.get('/api/words/status', headers={'Authorization': 'Bearer bob'}).get_json()['words']
    assert not (tmp_path / 'alice_parent').exists()
    assert client.get('/api/words/extra-review', headers=parent).status_code == 403
    assert client.post('/api/words/practice', headers=parent, json={}).status_code == 403


def test_parent_can_read_chat_but_cannot_send_as_the_student(client, monkeypatch):
    _mock_parent_session(monkeypatch)
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web.chat_room, 'get_messages', lambda **kwargs: [])
    parent = {'Authorization': 'Bearer parent-test'}
    assert client.get('/api/chat/messages', headers=parent).get_json() == {'messages': []}
    assert client.post('/api/chat/messages', headers=parent, json={'body': '消息'}).status_code == 403


def test_parent_can_update_student_learning_limits(client, monkeypatch, tmp_path) -> None:
    _mock_parent_session(monkeypatch)
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)

    initial = client.get(
        "/api/user/learning-settings",
        headers={"Authorization": "Bearer parent-test"},
    )
    assert initial.status_code == 200
    assert initial.get_json()["daily_review_limit"] == 120
    assert initial.get_json()["new_words_are_automatic"] is True
    assert initial.get_json()["minimum_review_share_percent"] == 60

    settings_path = web._user_learning_settings_path("alice")
    settings_path.parent.mkdir(parents=True, exist_ok=True)
    settings_path.write_text(
        '{"daily_review_limit": 300, "daily_new_word_limit": 100}',
        encoding="utf-8",
    )

    updated = client.patch(
        "/api/user/learning-settings",
        headers={"Authorization": "Bearer parent-test"},
        json={"daily_review_limit": 240},
    )
    assert updated.status_code == 200
    assert updated.get_json()["daily_review_limit"] == 240

    saved = web._read_user_learning_settings("alice")
    assert saved == {"daily_review_limit": 240}


@pytest.mark.parametrize(
    "payload",
    [
        {"daily_review_limit": 0},
        {"daily_review_limit": 301},
        {"daily_review_limit": 100.5},
        {"daily_review_limit": True},
    ],
)
def test_parent_learning_limits_validate_bounds(
    client,
    monkeypatch,
    tmp_path,
    payload,
) -> None:
    _mock_parent_session(monkeypatch)
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)

    response = client.patch(
        "/api/user/learning-settings",
        headers={"Authorization": "Bearer parent-test"},
        json=payload,
    )
    assert response.status_code == 400


def test_student_cannot_update_learning_limits(client, monkeypatch) -> None:
    student = {"password_hash": "unused", "enabled": True}
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: student)

    response = client.patch(
        "/api/user/learning-settings",
        headers={"Authorization": "Bearer student-test"},
        json={"daily_review_limit": 200},
    )
    assert response.status_code == 403


def test_unused_invites_are_owner_scoped_recoverable_and_removed_after_use(
    client, monkeypatch, tmp_path
) -> None:
    alice = {
        "password_hash": "unused",
        "created_at": "2026-01-01T00:00:00",
        "enabled": True,
        "invite_quota_limit": 15,
        "invite_quota_used": 0,
    }
    users = {"alice": alice}
    monkeypatch.setattr(web, "INVITES_FILE", tmp_path / "invites.json")
    monkeypatch.setattr(web, "INVITE_CODE_KEY_FILE", tmp_path / ".invite-code.key")
    monkeypatch.setattr(web, "INVITES_LOCK_FILE", tmp_path / ".invites.lock")
    monkeypatch.setattr(web, "_invite_fernet_cache", None)
    monkeypatch.delenv("INVITE_CODE_ENCRYPTION_SECRET", raising=False)
    monkeypatch.setattr(web, "verify_token", lambda token: "alice" if token == "test" else None)
    monkeypatch.setattr(web, "get_user", lambda username: users.get(username))
    monkeypatch.setattr(web, "load_users", lambda: users)
    monkeypatch.setattr(web, "mutate_users", lambda mutator, **kwargs: mutator(users))
    headers = {"Authorization": "Bearer test"}

    created = client.post("/api/user/invites", headers=headers, json={})
    assert created.status_code == 201
    code = created.get_json()["invite_code"]
    data = web.load_invites()
    stored = data["invites"][0]
    assert "code_ciphertext" in stored
    assert stored["code_ciphertext"] != code
    assert "invite_code" not in stored

    # Simulate a process restart: the generated key file must recover the same code.
    monkeypatch.setattr(web, "_invite_fernet_cache", None)

    data["invites"].extend(
        [
            {
                "id": "legacy-hash-only",
                "code_hash": web._hash_invite_code("LEGACY2345"),
                "created_at": "2026-01-01T01:00:00",
                "created_by": "alice",
                "created_by_kind": "user",
                "used_at": None,
                "used_by": None,
            },
            {
                "id": "other-user",
                "code_hash": web._hash_invite_code("OTHER23456"),
                "code_ciphertext": web._encrypt_invite_code_for_storage("OTHER23456"),
                "created_at": "2026-01-01T02:00:00",
                "created_by": "mallory",
                "created_by_kind": "user",
                "used_at": None,
                "used_by": None,
            },
        ]
    )
    web.save_invites(data)

    listed = client.get("/api/user/invites/unused", headers=headers)
    assert listed.status_code == 200
    assert listed.headers["Cache-Control"] == "private, no-store"
    rows = {row["id"]: row for row in listed.get_json()["invites"]}
    assert set(rows) == {stored["id"], "legacy-hash-only"}
    assert rows[stored["id"]]["invite_code"] == code
    assert rows[stored["id"]]["selectable"] is True
    assert rows["legacy-hash-only"]["selectable"] is False
    assert rows["legacy-hash-only"]["unavailable_reason"] == "legacy_hash_only"
    assert "invite_code" not in rows["legacy-hash-only"]

    public_rows = {
        row["id"]: row
        for row in client.get("/api/user/invites", headers=headers).get_json()["invites"]
    }
    assert public_rows[stored["id"]]["selectable"] is True
    assert public_rows["legacy-hash-only"]["selectable"] is False

    alice["enabled"] = False
    denied, denied_error = web.register_user_with_invite("blocked", "secret1", None, code)
    assert denied is False
    assert denied_error == "邀请码无效或已使用"
    assert next(
        row for row in web.load_invites()["invites"] if row["id"] == stored["id"]
    )["used_at"] is None
    alice["enabled"] = True

    ok, error = web.register_user_with_invite("bob", "secret1", None, code)
    assert ok is True
    assert error == ""
    consumed = next(row for row in web.load_invites()["invites"] if row["id"] == stored["id"])
    assert consumed["used_by"] == "bob"
    assert "code_ciphertext" not in consumed

    after_use = client.get("/api/user/invites/unused", headers=headers).get_json()["invites"]
    assert {row["id"] for row in after_use} == {"legacy-hash-only"}


def test_unused_invites_reject_parent_session(client, monkeypatch) -> None:
    users = {
        "alice": {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
        },
        "alice_parent": {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
            "role": "parent",
            "child_username": "alice",
        },
    }
    monkeypatch.setattr(web, "verify_token", lambda token: "alice_parent")
    monkeypatch.setattr(web, "get_user", lambda username: users.get(username))

    response = client.get(
        "/api/user/invites/unused",
        headers={"Authorization": "Bearer parent-test"},
    )

    assert response.status_code == 403


def test_save_invites_keeps_previous_file_when_serialization_fails(
    monkeypatch, tmp_path
) -> None:
    monkeypatch.setattr(web, "INVITES_FILE", tmp_path / "invites.json")
    original = {"invites": [{"id": "kept"}]}
    web.save_invites(original)

    def fail_dump(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr(web.json, "dump", fail_dump)
    with pytest.raises(OSError, match="disk full"):
        web.save_invites({"invites": [{"id": "replacement"}]})

    assert web.load_invites() == original
    assert not list(tmp_path.glob(".invites.json.*.tmp"))


def test_recover_invite_supports_legacy_secret_key_ciphertext(
    monkeypatch, tmp_path
) -> None:
    from cryptography.fernet import Fernet

    code = "LEGACYKEY2"
    legacy_secret = "previous-secret"
    legacy_key = web.base64.urlsafe_b64encode(
        web.hashlib.sha256(
            (legacy_secret + "|english_reciter.invites.v1").encode("utf-8")
        ).digest()
    )
    ciphertext = web._INVITE_CODE_ENC_PREFIX + Fernet(legacy_key).encrypt(
        code.encode("utf-8")
    ).decode("ascii")
    current_key_file = tmp_path / ".invite-code.key"
    current_key_file.write_bytes(Fernet.generate_key())
    monkeypatch.setattr(web, "INVITE_CODE_KEY_FILE", current_key_file)
    monkeypatch.setattr(web, "_invite_fernet_cache", None)
    monkeypatch.delenv("INVITE_CODE_ENCRYPTION_SECRET", raising=False)
    monkeypatch.setenv("SECRET_KEY", legacy_secret)

    recovered = web._recover_invite_code(
        {
            "id": "legacy-secret",
            "code_hash": web._hash_invite_code(code),
            "code_ciphertext": ciphertext,
            "used_at": None,
        }
    )

    assert recovered == code


def test_purge_user_removes_owned_invites_before_username_can_be_reused(
    monkeypatch, tmp_path
) -> None:
    users = {
        "alice": {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
        },
        "alice_parent": {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
            "role": "parent",
            "child_username": "alice",
        },
    }
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)
    monkeypatch.setattr(web, "INVITES_FILE", tmp_path / "invites.json")
    monkeypatch.setattr(web, "INVITES_LOCK_FILE", tmp_path / ".invites.lock")
    monkeypatch.setattr(web, "mutate_users", lambda mutator, **kwargs: mutator(users))
    monkeypatch.setattr(web, "get_user", lambda username: users.get(username))
    monkeypatch.setattr(web, "_revoke_user_tokens", lambda username: None)
    monkeypatch.setattr(web.challenges_mod, "purge_user_challenges_refs", lambda *args: None)
    (tmp_path / "alice").mkdir()
    (tmp_path / "alice" / "old-data.json").write_text("{}", encoding="utf-8")
    web.save_invites(
        {
            "invites": [
                {
                    "id": "owned-unused",
                    "created_by": "alice",
                    "created_by_kind": "user",
                    "used_at": None,
                },
                {
                    "id": "owned-used",
                    "created_by": "alice",
                    "created_by_kind": "user",
                    "used_at": "2026-01-02T00:00:00",
                },
                {
                    "id": "other",
                    "created_by": "mallory",
                    "created_by_kind": "user",
                    "used_at": None,
                },
            ]
        }
    )

    web._purge_student_account_completely("alice")

    assert "alice" not in users
    assert "alice_parent" not in users
    assert [row["id"] for row in web.load_invites()["invites"]] == ["other"]
    assert not (tmp_path / "alice").exists()


def test_purge_user_restores_directory_when_user_transaction_fails(
    monkeypatch, tmp_path
) -> None:
    user = {
        "password_hash": "unused",
        "created_at": "2026-01-01T00:00:00",
        "enabled": True,
    }
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)
    monkeypatch.setattr(web, "INVITES_FILE", tmp_path / "invites.json")
    monkeypatch.setattr(web, "INVITES_LOCK_FILE", tmp_path / ".invites.lock")
    monkeypatch.setattr(web, "get_user", lambda username: user if username == "alice" else None)

    def fail_mutate(_mutator, **kwargs):
        raise RuntimeError("sqlite failed")

    monkeypatch.setattr(web, "mutate_users", fail_mutate)
    user_dir = tmp_path / "alice"
    user_dir.mkdir()
    (user_dir / "learning_data.json").write_text("{}", encoding="utf-8")
    original_invites = {"invites": [{"id": "kept"}]}
    web.save_invites(original_invites)

    with pytest.raises(RuntimeError, match="sqlite failed"):
        web._purge_student_account_completely("alice")

    assert (user_dir / "learning_data.json").is_file()
    assert web.load_invites() == original_invites


@pytest.mark.parametrize("payload", ["null", "[]", "{broken"])
def test_login_rejects_non_object_or_malformed_json(client, payload: str) -> None:
    response = client.post(
        "/api/auth/login",
        data=payload,
        content_type="application/json",
    )
    assert response.status_code == 400
    assert response.get_json()["error"] == "无效的JSON数据"


def test_register_rejects_non_object_json(client) -> None:
    response = client.post(
        "/api/auth/register",
        data="null",
        content_type="application/json",
    )
    assert response.status_code == 400
    assert response.get_json()["error"] == "无效的JSON数据"


def test_login_accepts_json_content_type_with_charset(client, monkeypatch) -> None:
    monkeypatch.setattr(web, "resolve_username", lambda username: username)
    monkeypatch.setattr(web, "verify_user", lambda username, password: True)
    monkeypatch.setattr(
        web,
        "get_user",
        lambda username: {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
        },
    )
    monkeypatch.setattr(web, "create_token", lambda username: "test-token")
    monkeypatch.setattr(
        web,
        "_auth_session_payload",
        lambda username: {
            "login_username": username,
            "is_parent": False,
            "child_username": None,
            "system_broadcast": None,
        },
    )

    response = client.post(
        "/api/auth/login",
        data='{"username":"alice","password":"secret"}',
        content_type="application/json; charset=UTF-8",
    )

    assert response.status_code == 200
    assert response.get_json()["access_token"] == "test-token"


def test_login_resolves_username_without_case_sensitivity(client, monkeypatch) -> None:
    calls = []
    user = {
        "password_hash": "unused",
        "created_at": "2026-01-01T00:00:00",
        "enabled": True,
    }
    monkeypatch.setattr(web, "resolve_username", lambda username: "Alice")
    monkeypatch.setattr(
        web,
        "verify_user",
        lambda username, password: calls.append((username, password)) or True,
    )
    monkeypatch.setattr(web, "get_user", lambda username: user)
    monkeypatch.setattr(web, "create_token", lambda username: f"token-for-{username}")
    monkeypatch.setattr(
        web,
        "_auth_session_payload",
        lambda username: {
            "login_username": username,
            "is_parent": False,
            "child_username": None,
            "system_broadcast": None,
        },
    )

    response = client.post(
        "/api/auth/login",
        json={"username": "aLiCe", "password": "secret"},
    )

    assert response.status_code == 200
    assert calls == [("Alice", "secret")]
    assert response.get_json()["username"] == "Alice"
    assert response.get_json()["login_username"] == "Alice"
    assert response.get_json()["access_token"] == "token-for-Alice"


def test_registration_rejects_username_that_differs_only_by_case(
    monkeypatch, tmp_path, isolated_user_store
) -> None:
    users = {
        "Alice": {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
        }
    }
    invite_code = "CASETEST123"
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)
    monkeypatch.setattr(web, "INVITES_FILE", tmp_path / "invites.json")
    monkeypatch.setattr(web, "INVITES_LOCK_FILE", tmp_path / ".invites.lock")
    isolated_user_store.save_users(users)
    web.save_invites(
        {
            "invites": [
                {
                    "id": "case-test",
                    "code_hash": web._hash_invite_code(invite_code),
                    "created_by_kind": "admin",
                    "used_at": None,
                }
            ]
        }
    )

    ok, error = web.register_user_with_invite("alice", "secret1", None, invite_code)

    assert ok is False
    assert error == "用户名已存在"
    assert web.load_invites()["invites"][0]["used_at"] is None
    assert set(isolated_user_store.load_users()) == {"Alice"}


def test_parent_creation_rejects_case_variant_of_existing_login(
    client, monkeypatch, isolated_user_store
) -> None:
    account = {'password_hash': 'untouched', 'created_at': '2026-01-01T00:00:00', 'enabled': True}
    isolated_user_store.save_users({'alice': dict(account), 'ALICE_PARENT': dict(account)})
    monkeypatch.setattr(web, 'verify_admin_token', lambda token: True)

    response = client.patch(
        '/api/admin/users/alice/parent',
        headers={'Authorization': 'Bearer admin-test'}, json={'enabled': True},
    )

    assert response.status_code == 400
    assert response.get_json()['error'] == '家长登录名已被占用'
    assert set(isolated_user_store.load_users()) == {'alice', 'ALICE_PARENT'}
    assert isolated_user_store.get_user('ALICE_PARENT')['password_hash'] == 'untouched'


def test_bootstrap_does_not_overwrite_corrupted_learning_data(
    client, monkeypatch, tmp_path
) -> None:
    user = {"password_hash": "unused", "enabled": True}
    monkeypatch.setattr(web, "DATA_DIR", tmp_path)
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(web, "get_user", lambda username: user)
    web._invalidate_user_reciter_cache("alice")
    user_dir = tmp_path / "alice"
    user_dir.mkdir()
    learning_data = user_dir / "learning_data.json"
    learning_data.write_text('{broken-learning-data', encoding="utf-8")

    response = client.get(
        "/api/bootstrap",
        headers={"Authorization": "Bearer test"},
    )

    assert response.status_code == 503
    assert "原有进度未被修改" in response.get_json()["error"]
    assert learning_data.read_text(encoding="utf-8") == '{broken-learning-data'
    web._invalidate_user_reciter_cache("alice")


def test_wordbank_search_builds_english_candidates_once_per_term(client, monkeypatch) -> None:
    monkeypatch.setattr(web, "verify_token", lambda token: "alice")
    monkeypatch.setattr(
        web,
        "get_user",
        lambda username: {
            "password_hash": "unused",
            "created_at": "2026-01-01T00:00:00",
            "enabled": True,
        },
    )
    monkeypatch.setattr(web, "_rate_allow", lambda key, limit: True)
    rows = [
        {"english": "apple", "chinese": "苹果"},
        {"english": "banana", "chinese": "香蕉"},
        {"english": "orange", "chinese": "橙子"},
    ]
    monkeypatch.setattr(web, "merge_wordbank_rows_for_search", lambda level: (rows, {"apple", "banana", "orange"}))
    monkeypatch.setattr(web, "get_wordbank_lemma_mappings", lambda: {})
    monkeypatch.setattr(
        web,
        "_first_lemma_in_csv_with_kind",
        lambda term, *args: (("apple", "plural") if term == "apples" else (term, "surface")),
    )
    candidate_calls = []

    def candidates(term, *args):
        candidate_calls.append(term)
        yield ("apple" if term == "apples" else term), "test"

    monkeypatch.setattr(web, "_iter_csv_lemma_candidates", candidates)

    response = client.get(
        "/api/wordbank/csv/search?q=apples,banana&nlp=0&heuristics=1",
        headers={"Authorization": "Bearer test"},
    )

    assert response.status_code == 200
    assert [row["english"] for row in response.get_json()["words"]] == ["apple", "banana"]
    assert candidate_calls == ["apples", "banana"]


def test_combined_word_response_finalizes_gaokao_candidate(monkeypatch) -> None:
    raw = _new_v2_entry()
    finalized = web.wordbank_v2.finalize_v2_entry_from_deepseek(raw)
    assert finalized is not None
    monkeypatch.setattr(web.gaokao_questions, 'has_complete_questions', lambda *args, **kwargs: False)
    monkeypatch.setattr(web.gaokao_questions, 'has_pending_candidate', lambda *args, **kwargs: False)

    records, errors = web.finalize_combined_gaokao_candidates([raw], [finalized])

    assert errors == {}
    assert records['novel']['record']['word_key'] == 'novel'
    assert records['novel']['record']['context']['prompt'].count('____') == 1
    assert records['novel']['raw']['context_distractors'] == ['poem', 'report', 'letter']


def test_combined_word_generation_uses_one_ai_request(monkeypatch) -> None:
    calls = []

    def chat(messages, max_tokens, **kwargs):
        calls.append((messages[-1]['content'], max_tokens))
        return json.dumps([_new_v2_entry()], ensure_ascii=False)

    monkeypatch.setattr(web, '_deepseek_chat', chat)

    rows = web.deepseek_generate_word_entries_v2(
        ['novel'],
        level='高中',
        include_gaokao_candidate=True,
    )

    assert len(calls) == 1
    assert 'gaokao_question' in calls[0][0]
    assert rows[0]['gaokao_question']['context_distractors'] == ['poem', 'report', 'letter']


def test_combined_gaokao_question_summary_defers_audit_call(monkeypatch) -> None:
    generated = {'novel': {'word_key': 'novel'}}
    monkeypatch.setattr(web.gaokao_questions, 'has_complete_questions', lambda *args, **kwargs: True)
    monkeypatch.setattr(
        web,
        '_deepseek_chat',
        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError('unexpected AI call')),
    )

    result = web._publish_combined_gaokao_questions_for_new_entries(
        [_new_v2_entry()],
        generated,
        {},
    )

    assert result['generated_words'] == ['novel']
    assert result['approved_words'] == []
    assert result['rejected_words'] == []
    assert result['audit_retry_words'] == ['novel']


def test_combined_gaokao_question_summary_reports_generation_failure(monkeypatch) -> None:
    monkeypatch.setattr(web.gaokao_questions, 'has_complete_questions', lambda *args, **kwargs: False)

    result = web._publish_combined_gaokao_questions_for_new_entries(
        [_new_v2_entry()],
        {},
        {'novel': 'local validation failed'},
    )

    assert result['approved_words'] == []
    assert result['generation_failed_words'] == ['novel']
    assert result['audit_retry_words'] == []


def test_vocab_import_queues_gaokao_question_for_async_audit(
    client,
    monkeypatch,
) -> None:
    raw_entry = _new_v2_entry()
    entry = web.wordbank_v2.finalize_v2_entry_from_deepseek(raw_entry)
    assert entry is not None
    staged = []
    generation_calls = []
    persisted_questions = []
    monkeypatch.setattr(web, 'verify_token', lambda token: 'alice')
    monkeypatch.setattr(
        web,
        'get_user',
        lambda username: {'password_hash': 'unused', 'enabled': True},
    )
    monkeypatch.setattr(web, 'is_paid_user', lambda username: True)
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web, '_read_troubles_unlocked', lambda: {'mappings': {}, 'difficult': {}})
    monkeypatch.setattr(web, '_vocab_import_spacy_accepts_surface', lambda *args: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web.wordbank_v2, 'get_v2_english_key_set', lambda: set())
    def generate(words, level='', include_gaokao_candidate=False):
        generation_calls.append((words, level, include_gaokao_candidate))
        return [raw_entry]

    monkeypatch.setattr(web, 'deepseek_generate_word_entries_v2', generate)
    monkeypatch.setattr(
        web,
        'accumulate_valid_deepseek_v2_entries',
        lambda entries, **kwargs: ([entry], {'novel'}),
    )
    monkeypatch.setattr(web.wordbank_v2, 'append_words_v2_entries', lambda rows: (1, []))
    monkeypatch.setattr(web.wordbank_v2, 'invalidate_words_v2_cache', lambda: None)
    monkeypatch.setattr(web, 'invalidate_merge_wordbank_rows_cache', lambda: None)
    monkeypatch.setattr(
        web,
        'finalize_combined_gaokao_candidates',
        lambda raw_entries, rows: ({'novel': {'word_key': 'novel'}}, {}),
    )
    monkeypatch.setattr(
        web.gaokao_questions,
        'persist_candidate_pool_result',
        lambda records, errors: persisted_questions.append((records, errors)),
    )

    def stage(entries, records, errors):
        staged.append((entries, records, errors))
        return {
            'requested': 1,
            'eligible': 1,
            'candidates_generated': 1,
            'approved': 0,
            'already_published': 0,
            'rejected': 0,
            'generation_failed': 0,
            'audit_retry': 1,
            'skipped_no_source': 0,
            'generated_words': ['novel'],
            'approved_words': [],
            'rejected_words': [],
            'generation_failed_words': [],
            'audit_retry_words': ['novel'],
            'skipped_words': [],
        }

    monkeypatch.setattr(web, '_publish_combined_gaokao_questions_for_new_entries', stage)

    response = client.post(
        '/api/wordbank/csv/import-words',
        headers={'Authorization': 'Bearer test'},
        json={
            'words': 'novel',
            'level': '高中',
            'also_add_to_queue': False,
        },
    )

    assert response.status_code == 200
    body = response.get_json()
    assert generation_calls == [(['novel'], '高中', True)]
    assert persisted_questions == [({'novel': {'word_key': 'novel'}}, {})]
    assert staged == [([entry], {'novel': {'word_key': 'novel'}}, {})]
    assert body['gaokao_questions']['approved_words'] == []
    assert body['gaokao_questions']['audit_retry_words'] == ['novel']
    assert '1 个高考题待后台自动补全' in body['message']


def test_vocab_import_enqueues_persisted_job_in_production(client, monkeypatch) -> None:
    queued = []

    class Store:
        def enqueue(self, kind, username, payload):
            queued.append((kind, username, payload))
            return {'job_id': 'a' * 32, 'status': 'queued'}

    monkeypatch.setattr(web, 'verify_token', lambda token: 'alice')
    monkeypatch.setattr(
        web,
        'get_user',
        lambda username: {'password_hash': 'unused', 'enabled': True},
    )
    monkeypatch.setattr(web, 'is_paid_user', lambda username: True)
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web, '_import_jobs_async_enabled', lambda: True)
    monkeypatch.setattr(web, '_import_job_store', lambda: Store())

    response = client.post(
        '/api/wordbank/csv/import-words',
        headers={'Authorization': 'Bearer test'},
        json={'words': 'apple, book', 'level': '高中', 'also_add_to_queue': False},
    )

    assert response.status_code == 202
    assert response.get_json()['job_id'] == 'a' * 32
    assert queued == [(
        'vocab_import',
        'alice',
        {'words': 'apple, book', 'level': '高中', 'also_add_to_queue': False},
    )]


def test_paid_article_extract_enqueues_background_job(client, monkeypatch) -> None:
    queued = []

    class Store:
        def enqueue(self, kind, username, payload):
            queued.append((kind, username, payload))
            return {'job_id': 'b' * 32, 'status': 'queued'}

    monkeypatch.setattr(web, 'verify_token', lambda token: 'alice')
    monkeypatch.setattr(
        web,
        'get_user',
        lambda username: {'password_hash': 'unused', 'enabled': True},
    )
    monkeypatch.setattr(web, 'get_user_plan', lambda username: 'paid')
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web, '_import_jobs_async_enabled', lambda: True)
    monkeypatch.setattr(web, '_import_job_store', lambda: Store())

    response = client.post(
        '/api/words/import-from-article',
        headers={'Authorization': 'Bearer test'},
        json={'text': 'A short English article.', 'extract_mode': 'spacy'},
    )

    assert response.status_code == 202
    assert response.get_json()['job_id'] == 'b' * 32
    assert queued == [(
        'article_extract',
        'alice',
        {'text': 'A short English article.', 'extract_mode': 'spacy'},
    )]


def test_vocab_import_keeps_wordbank_success_when_gaokao_pipeline_crashes(
    client,
    monkeypatch,
) -> None:
    raw_entry = _new_v2_entry()
    entry = web.wordbank_v2.finalize_v2_entry_from_deepseek(raw_entry)
    assert entry is not None
    monkeypatch.setattr(web, 'verify_token', lambda token: 'alice')
    monkeypatch.setattr(
        web,
        'get_user',
        lambda username: {'password_hash': 'unused', 'enabled': True},
    )
    monkeypatch.setattr(web, 'is_paid_user', lambda username: True)
    monkeypatch.setattr(web, '_rate_allow', lambda *args: True)
    monkeypatch.setattr(web, '_read_troubles_unlocked', lambda: {'mappings': {}, 'difficult': {}})
    monkeypatch.setattr(web, '_vocab_import_spacy_accepts_surface', lambda *args: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web.wordbank_v2, 'get_v2_english_key_set', lambda: set())
    monkeypatch.setattr(
        web,
        'deepseek_generate_word_entries_v2',
        lambda words, level='', include_gaokao_candidate=False: [raw_entry],
    )
    monkeypatch.setattr(
        web,
        'accumulate_valid_deepseek_v2_entries',
        lambda entries, **kwargs: ([entry], {'novel'}),
    )
    monkeypatch.setattr(web.wordbank_v2, 'append_words_v2_entries', lambda rows: (1, []))
    monkeypatch.setattr(web.wordbank_v2, 'invalidate_words_v2_cache', lambda: None)
    monkeypatch.setattr(web, 'invalidate_merge_wordbank_rows_cache', lambda: None)
    monkeypatch.setattr(
        web,
        'finalize_combined_gaokao_candidates',
        lambda raw_entries, rows: ({'novel': {'word_key': 'novel'}}, {}),
    )
    monkeypatch.setattr(web.gaokao_questions, 'persist_candidate_pool_result', lambda *args: None)
    monkeypatch.setattr(
        web,
        '_publish_combined_gaokao_questions_for_new_entries',
        lambda entries, records, errors: (_ for _ in ()).throw(
            OSError('question bank unavailable')
        ),
    )

    response = client.post(
        '/api/wordbank/csv/import-words',
        headers={'Authorization': 'Bearer test'},
        json={'words': 'novel', 'also_add_to_queue': False},
    )

    assert response.status_code == 200
    body = response.get_json()
    assert body['new_in_csv'] == 1
    assert body['gaokao_questions']['generation_failed_words'] == ['novel']
    assert '1 个高考题待后台自动补全' in body['message']


def _auto_backfill_settings() -> dict:
    return {
        'enabled': True,
        'trigger_words': 30,
        'job_words': 30,
        'request_words': 10,
        'check_interval_seconds': 300,
        'minimum_run_interval_seconds': 1800,
    }


def _current_auto_retry_failure() -> dict:
    return {
        'attempts': 1,
        'auto_retry_pipeline_version': (
            web.gaokao_questions.AUTO_RETRY_PIPELINE_VERSION
        ),
    }


def test_auto_backfill_request_size_is_fixed_at_ten(monkeypatch) -> None:
    monkeypatch.setenv('GAOKAO_AUTO_BACKFILL_BATCH_WORDS', '30')

    settings = web._gaokao_auto_backfill_settings()
    assert settings['trigger_words'] == 30
    assert settings['job_words'] == 30
    assert settings['request_words'] == 10


def test_generate_gaokao_question_batches_uses_three_ten_word_requests(monkeypatch) -> None:
    sources = [
        {'english': f'word-{index}'}
        for index in range(30)
    ]
    batches = []
    deepseek_calls = []
    diagnostics = []

    def deepseek_chat(messages, **kwargs):
        deepseek_calls.append((messages, kwargs))
        return 'unused'

    def generate(batch, chat, **kwargs):
        batches.append(([row['english'] for row in batch], kwargs))
        chat([{'role': 'user', 'content': 'prompt'}], 10200)
        return {
            'generated': len(batch),
            'failed': 0,
            'generated_words': [row['english'] for row in batch],
            'failed_words': [],
        }

    monkeypatch.setattr(
        web.gaokao_questions,
        'generate_audited_and_persist',
        generate,
    )
    monkeypatch.setattr(web, '_deepseek_chat', deepseek_chat)

    result = web.generate_gaokao_question_batches(
        sources,
        batch_size=30,
        diagnostic=diagnostics.append,
    )

    assert [len(batch) for batch, _ in batches] == [10, 10, 10]
    assert deepseek_calls == [
        (
            [{'role': 'user', 'content': 'prompt'}],
            {
                'max_tokens': 10200,
                'temperature': 0.0,
                'thinking': False,
                'timeout_sec': 300,
                'strict_errors': True,
            },
        ),
    ] * 3
    assert all(
        kwargs == {
            'audit_chat': web._gaokao_audit_chat,
            'force': False,
            'refresh_prompt': False,
            'diagnostic': diagnostics.append,
            'max_generation_attempts': 2,
            'audit_identity': web._gaokao_audit_identity(),
            'retry_failed': False,
            'source_lookup': web._current_gaokao_source,
        }
        for _, kwargs in batches
    )
    assert result['generated'] == 30
    assert result['failed'] == 0


def test_deepseek_chat_logs_prompt_cache_usage(monkeypatch, caplog) -> None:
    response_body = json.dumps({
        'choices': [{'message': {'content': '[]'}}],
        'usage': {
            'prompt_cache_hit_tokens': 800,
            'prompt_cache_miss_tokens': 200,
        },
    }).encode('utf-8')

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def read(self):
            return response_body

    requests = []

    def urlopen(request, **kwargs):
        requests.append((json.loads(request.data), kwargs))
        return Response()

    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web.urllib.request, 'urlopen', urlopen)

    with caplog.at_level('INFO', logger=web.logger.name):
        reply = web._deepseek_chat(
            [{'role': 'user', 'content': 'prompt'}],
            thinking=True,
            timeout_sec=300,
        )

    assert reply == '[]'
    assert requests[0][0]['thinking'] == {'type': 'enabled'}
    assert requests[0][1]['timeout'] == 300
    assert 'DeepSeek 缓存: hit_tokens=800 miss_tokens=200 hit_ratio=80.0%' in caplog.text


def test_auto_backfill_queue_excludes_legacy_and_unrecorded_failures(monkeypatch) -> None:
    sources = [
        {'english': 'failed-import'},
        {'english': 'historical-gap'},
    ]
    monkeypatch.setattr(
        web.gaokao_questions,
        'failure_records',
        lambda: {
                'failed-import': _current_auto_retry_failure(),
                'historical-gap': {'attempts': 1},
        },
    )
    monkeypatch.setattr(web.gaokao_questions, 'missing_sources', lambda rows: rows)

    assert web.gaokao_failed_question_sources(sources) == [sources[0]]


def test_auto_backfill_claims_only_thirty_and_obeys_cooldown(
    monkeypatch,
    tmp_path,
) -> None:
    sources = [{'english': f'word-{index:02d}'} for index in range(35)]
    monkeypatch.setattr(web.gaokao_questions, 'automatic_retry_queue', lambda now: {
        row['english']: {'first_pending_at': now.isoformat(), 'last_attempt_at': ''} for row in sources
    })
    calls = []
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', _auto_backfill_settings)
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda now: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level='': sources)
    monkeypatch.setattr(
        web.gaokao_questions,
        'failure_records',
        lambda: {
                row['english']: _current_auto_retry_failure() for row in sources
        },
    )
    monkeypatch.setattr(web.gaokao_questions, 'missing_sources', lambda rows: rows)
    monkeypatch.setattr(
        web.gaokao_backfill,
        'GENERATION_LOCK_FILE',
        tmp_path / '.backfill.lock',
    )
    monkeypatch.setattr(
        web.gaokao_backfill,
        'AUTO_STATE_FILE',
        tmp_path / 'backfill-state.json',
    )

    def generate(selected, **kwargs):
        calls.append(([row['english'] for row in selected], kwargs))
        return {
            'requested': len(selected),
            'generated': len(selected),
            'failed': 0,
            'generated_words': [row['english'] for row in selected],
            'failed_words': [],
        }

    monkeypatch.setattr(web, 'generate_gaokao_question_batches', generate)
    now = datetime(2026, 8, 24, 0, 30, tzinfo=timezone.utc)

    first = web._run_gaokao_auto_backfill_once(now)
    second = web._run_gaokao_auto_backfill_once(now)

    assert first['status'] == 'completed'
    assert first['pending'] == 35
    assert len(calls) == 1
    assert len(calls[0][0]) == 30
    assert calls[0][1]['batch_size'] == 10
    assert second['status'] == 'cooldown'


def test_auto_backfill_audits_thirty_import_candidates_off_peak(
    monkeypatch,
    tmp_path,
) -> None:
    _use_private_question_bank(monkeypatch, tmp_path)
    sources = [{'english': f'word-{index:02d}'} for index in range(30)]
    pools = {source['english']: {'pool': index, 'source': source} for index, source in enumerate(sources)}
    monkeypatch.setattr(web.gaokao_questions, 'automatic_retry_queue', lambda now: {
        key: {'first_pending_at': now.isoformat(), 'last_attempt_at': ''} for key in pools
    })
    calls = []
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', _auto_backfill_settings)
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda now: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level='': sources)
    monkeypatch.setattr(web, 'gaokao_failed_question_sources', lambda sources: [])
    monkeypatch.setattr(web.gaokao_questions, 'pending_candidate_pools', lambda: pools)
    monkeypatch.setattr(
        web.gaokao_backfill,
        'GENERATION_LOCK_FILE',
        tmp_path / '.backfill.lock',
    )
    monkeypatch.setattr(
        web.gaokao_backfill,
        'AUTO_STATE_FILE',
        tmp_path / 'backfill-state.json',
    )

    def audit(selected, **kwargs):
        calls.append((selected, kwargs))
        return {
            'pending': len(selected),
            'approved': len(selected),
            'rejected': 0,
            'retry': 0,
            'approved_words': list(selected),
            'rejected_words': [],
            'retry_words': [],
        }

    monkeypatch.setattr(web, 'audit_gaokao_candidate_pool_batches', audit)
    monkeypatch.setattr(
        web,
        'generate_gaokao_question_batches',
        lambda *args, **kwargs: (_ for _ in ()).throw(
            AssertionError('audit-only job must not regenerate candidates')
        ),
    )

    result = web._run_gaokao_auto_backfill_once(
        datetime(2026, 8, 24, 0, 30, tzinfo=timezone.utc)
    )

    assert result['status'] == 'completed'
    assert result['pending'] == 30
    assert result['generated'] == 30
    assert result['audited'] == 30
    assert len(calls) == 1
    assert list(calls[0][0]) == list(pools)
    assert calls[0][1]['batch_size'] == 10


def test_auto_backfill_waits_until_thirty_are_pending(monkeypatch, tmp_path) -> None:
    sources = [{'english': f'word-{index:02d}'} for index in range(29)]
    monkeypatch.setattr(web.gaokao_questions, 'automatic_retry_queue', lambda now: {
        row['english']: {'first_pending_at': now.isoformat(), 'last_attempt_at': ''} for row in sources
    })
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', _auto_backfill_settings)
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda now: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level='': sources)
    monkeypatch.setattr(
        web.gaokao_questions,
        'failure_records',
        lambda: {
                row['english']: _current_auto_retry_failure() for row in sources
        },
    )
    monkeypatch.setattr(web.gaokao_questions, 'missing_sources', lambda rows: rows)
    monkeypatch.setattr(
        web.gaokao_backfill,
        'GENERATION_LOCK_FILE',
        tmp_path / '.backfill.lock',
    )
    monkeypatch.setattr(
        web.gaokao_backfill,
        'AUTO_STATE_FILE',
        tmp_path / 'backfill-state.json',
    )

    result = web._run_gaokao_auto_backfill_once(
        datetime(2026, 8, 24, 0, 30, tzinfo=timezone.utc)
    )

    assert result == {
        'status': 'below_threshold',
        'pending': 29,
        'threshold': 30,
    }


def test_gunicorn_style_request_starts_auto_backfill_scheduler(monkeypatch) -> None:
    starts = []
    monkeypatch.setitem(web.app.config, 'TESTING', False)
    monkeypatch.setattr(
        web,
        'start_gaokao_auto_backfill_scheduler',
        lambda: starts.append(True) or True,
    )

    with web.app.test_client() as request_client:
        response = request_client.get('/api/health')

    assert response.status_code == 200
    assert starts == [True]


def test_testing_request_does_not_start_auto_backfill_scheduler(monkeypatch) -> None:
    starts = []
    monkeypatch.setitem(web.app.config, 'TESTING', True)
    monkeypatch.setattr(
        web,
        'start_gaokao_auto_backfill_scheduler',
        lambda: starts.append(True) or True,
    )

    with web.app.test_client() as request_client:
        response = request_client.get('/api/health')

    assert response.status_code == 200
    assert starts == []


def test_auto_backfill_drains_one_old_failure_after_backoff(monkeypatch, tmp_path):
    from datetime import timedelta

    _use_private_question_bank(monkeypatch, tmp_path)
    web.gaokao_questions.persist_candidate_pool_result({}, {'benefit': 'temporary failure'})
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', _auto_backfill_settings)
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda now: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    source = _semantic_source()
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level: [source])
    monkeypatch.setattr(web.gaokao_backfill, 'GENERATION_LOCK_FILE', tmp_path / '.job.lock')
    monkeypatch.setattr(web.gaokao_backfill, 'AUTO_STATE_FILE', tmp_path / 'state.json')
    calls = []

    def generate(sources, **kwargs):
        calls.append(sources)
        return {'generated': 1, 'failed': 0, 'generated_words': ['benefit']}

    monkeypatch.setattr(web, 'generate_gaokao_question_batches', generate)
    now = datetime.now(timezone.utc)
    assert web._run_gaokao_auto_backfill_once(now)['status'] == 'below_threshold'
    result = web._run_gaokao_auto_backfill_once(now + timedelta(hours=2))
    assert result['status'] == 'completed'
    assert result['generated'] == 1
    assert calls == [[source]]


def test_auto_backfill_drains_one_old_candidate(monkeypatch, tmp_path):
    from datetime import timedelta

    _use_private_question_bank(monkeypatch, tmp_path)
    raw = _new_v2_entry()
    entry = web.wordbank_v2.finalize_v2_entry_from_deepseek(raw)
    pools, errors = web.finalize_combined_gaokao_candidates([raw], [entry])
    assert not errors
    web.gaokao_questions.persist_candidate_pool_result(pools, {})
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', _auto_backfill_settings)
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda now: True)
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level: [pools['novel']['source']])
    monkeypatch.setattr(web.gaokao_backfill, 'GENERATION_LOCK_FILE', tmp_path / '.job.lock')
    monkeypatch.setattr(web.gaokao_backfill, 'AUTO_STATE_FILE', tmp_path / 'state.json')
    calls = []

    def audit(selected, **kwargs):
        calls.append(list(selected))
        return {'approved': 1, 'rejected': 0, 'retry': 0, 'approved_words': ['novel']}

    monkeypatch.setattr(web, 'audit_gaokao_candidate_pool_batches', audit)
    now = datetime.now(timezone.utc)
    assert web._run_gaokao_auto_backfill_once(now)['status'] == 'below_threshold'
    assert web._run_gaokao_auto_backfill_once(now + timedelta(hours=2))['status'] == 'completed'
    assert calls == [['novel']]


def test_deepseek_transient_errors_are_retryable():
    assert web._deepseek_error_is_retryable(web.urllib.error.HTTPError('https://test', 500, 'server error', {}, None))
    assert web._deepseek_error_is_retryable(ConnectionResetError('reset'))
    assert not web._deepseek_error_is_retryable(web.urllib.error.HTTPError('https://test', 401, 'unauthorized', {}, None))


def test_gaokao_audit_model_can_be_configured_independently(monkeypatch):
    monkeypatch.setenv('GAOKAO_AUDIT_MODEL', 'audit-model')
    calls = []
    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: calls.append(kwargs))
    web._gaokao_audit_chat([], 2000)
    assert calls[0]['model'] == 'audit-model'
    assert calls[0]['temperature'] == 0


def test_question_refresh_dry_run_plans_reuse_without_full_bank_load(monkeypatch, tmp_path, capsys):
    from scripts import generate_gaokao_questions as script

    _use_private_question_bank(monkeypatch, tmp_path)
    source = _semantic_source()
    record = {**_semantic_record(), 'audit_version': 4, 'quality_gate': 'independent-semantic-audit-v4'}
    bank = web.gaokao_questions.empty_bank()
    bank['questions']['benefit'] = record
    web.gaokao_questions._write_bank_unlocked(bank)
    revision = web.gaokao_questions._question_store().revision()
    monkeypatch.setattr(script, '_sources', lambda level: [source])
    monkeypatch.setattr(web.gaokao_questions, 'load_bank', lambda: pytest.fail('dry-run must not decode the full bank'))
    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: pytest.fail('dry-run must not call AI'))
    monkeypatch.setattr(sys, 'argv', ['generate', '--refresh-prompt-version', '--dry-run'])
    assert script.main() == 0
    output = capsys.readouterr().out
    assert '复用旧题=1' in output and '需要生成=0' in output
    assert 'reaudit benefit' in output
    assert web.gaokao_questions._question_store().revision() == revision


def test_question_script_all_shares_limit_and_does_not_repeat_failed_audit(monkeypatch, tmp_path):
    from scripts import generate_gaokao_questions as script

    _use_private_question_bank(monkeypatch, tmp_path)
    source = _semantic_source()
    monkeypatch.setattr(script, '_sources', lambda level: [source, {**source, 'english': 'second'}])
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web.gaokao_backfill, 'GENERATION_LOCK_FILE', tmp_path / '.job.lock')
    monkeypatch.setattr(sys, 'argv', ['generate', '--stage', 'all', '--limit', '1'])
    calls = []

    def generate(selected, **kwargs):
        calls.append(selected)
        pool = web.gaokao_questions.candidate_pool_from_published(source, _semantic_record())
        web.gaokao_questions.persist_candidate_pool_result({'benefit': pool}, {})
        return 0, 1

    monkeypatch.setattr(script, '_run_generation', generate)
    monkeypatch.setattr(script, '_run_audit', lambda *args, **kwargs: pytest.fail('all must not re-audit a processed word'))
    assert script.main() == 2
    assert calls == [[source]]


def test_question_audit_stage_respects_selected_sources(monkeypatch, tmp_path):
    from scripts import generate_gaokao_questions as script

    _use_private_question_bank(monkeypatch, tmp_path)
    source = _semantic_source()
    pool = web.gaokao_questions.candidate_pool_from_published(source, _semantic_record())
    web.gaokao_questions.persist_candidate_pool_result({'benefit': pool, 'unrelated': pool}, {})
    monkeypatch.setattr(script, '_sources', lambda level: [source])
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web.gaokao_backfill, 'GENERATION_LOCK_FILE', tmp_path / '.job.lock')
    monkeypatch.setattr(sys, 'argv', ['generate', '--stage', 'audit', '--limit', '1'])
    calls = []

    def audit(selected, **kwargs):
        calls.append((list(selected), kwargs['batch_size']))
        return 1, 0, 0

    monkeypatch.setattr(script, '_run_audit', audit)
    assert script.main() == 0
    assert calls == [(['benefit'], 10)]


def test_question_refresh_peak_hours_stops_before_ai(monkeypatch, tmp_path):
    from scripts import generate_gaokao_questions as script

    _use_private_question_bank(monkeypatch, tmp_path)
    monkeypatch.setattr(script, '_sources', lambda level: [_semantic_source()])
    monkeypatch.setattr(web.gaokao_backfill, 'is_deepseek_off_peak', lambda: False)
    monkeypatch.setattr(script, '_run_generation', lambda *args, **kwargs: pytest.fail('peak hours must not generate'))
    monkeypatch.setattr(sys, 'argv', ['generate', '--refresh-prompt-version', '--off-peak-only'])
    assert script.main() == 4


def test_question_refresh_peak_transition_guards_each_adapter_without_replacing_callbacks(monkeypatch):
    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: 'reply')
    generation_chat = web._gaokao_generation_chat
    audit_chat = web._gaokao_audit_chat
    states = iter([True, False])
    with pytest.raises(web.deepseek_policy.JobPaused), web.deepseek_policy.off_peak_requests(
        predicate=lambda: next(states),
    ):
        assert web._gaokao_generation_chat([], 100) == 'reply'
        web._gaokao_audit_chat([], 100)
    assert web._gaokao_generation_chat is generation_chat
    assert web._gaokao_audit_chat is audit_chat
    assert web._gaokao_audit_chat([], 100) == 'reply'


@pytest.mark.parametrize('access', ['payload', 'question', 'practice'])
@pytest.mark.parametrize('source_change', ['semantic', 'metadata', 'missing'])
def test_student_question_paths_validate_current_source_without_regeneration(
    client, monkeypatch, tmp_path, access, source_change,
):
    _use_private_question_bank(monkeypatch, tmp_path)
    record = _semantic_record()
    questions = web.gaokao_questions
    questions.persist_generation_result({'benefit': record}, {})
    revision = questions._question_store().revision()
    source = _semantic_source()
    if source_change == 'semantic':
        source = {**source, 'chinese': 'v. 获益', 'pos': 'v', 'source_hash': 'changed-meaning'}
    elif source_change == 'metadata':
        source = {**source, 'phonetic': '/corrected/', 'level': '大学', 'source_hash': 'changed-display'}
    else:
        source = None
    monkeypatch.setattr(web, '_current_gaokao_source', lambda key: source)
    monkeypatch.setattr(web, 'lookup_csv_word', lambda key: None)
    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: pytest.fail('student request must stay offline'))
    reciter = _SemanticReciter('recognition')
    reciter.task_item['question_id'] = record['recognition']['question_id']
    _mock_student_session(monkeypatch, reciter)
    usable = source_change == 'metadata'

    if access == 'payload':
        task = {'items': [reciter.task_item], 'plan': {'task_id': 'task-1'}}
        item = web._review_words_payload(reciter, [reciter.word], task)['words'][0]
        assert bool(item.get('question')) is usable
        assert item['question_required'] is not usable
        if usable:
            assert item['question']['phonetic'] == '/corrected/'
    else:
        body = {
            'word_id': 'question:item-1',
            'task_id': 'task-1',
            'task_item_id': 'item-1',
            'exercise_type': 'recognition',
            'question_id': record['recognition']['question_id'],
            'selected_option_id': record['recognition']['answer_option_id'],
            'review_event_id': 'source-change-event',
        }
        response = client.post(
            f'/api/words/{access}', headers={'Authorization': 'Bearer test'}, json=body,
        )
        if access == 'question':
            assert response.status_code == 200
            assert response.get_json()['fallback'] is not usable
            if usable:
                assert response.get_json()['question']['question_id'] == record['recognition']['question_id']
                assert response.get_json()['question']['phonetic'] == '/corrected/'
        else:
            assert response.status_code == (200 if usable else 409)
            assert (reciter.last_apply is not None) is usable
    assert questions._question_store().revision() == revision
    assert questions._question_store().get('questions', 'benefit') == record


@pytest.mark.parametrize('stage', ['generate', 'audit'])
@pytest.mark.parametrize('error', [
    web.deepseek_policy.DeepSeekRequestError('configuration', 'HTTP 401'),
    web.deepseek_policy.DeepSeekRequestError('transport', 'timeout', retryable=True),
    web.deepseek_policy.JobPaused('peak hours started'),
])
def test_question_batch_wrappers_propagate_request_failures_without_quality_penalty(
    monkeypatch, tmp_path, stage, error,
):
    _use_private_question_bank(monkeypatch, tmp_path)
    questions = web.gaokao_questions
    source = _semantic_source()
    pool = questions.candidate_pool_from_published(source, _semantic_record())
    questions.persist_candidate_pool_result({'benefit': pool}, {})
    previous_failures = questions.failure_records()
    previous_rejections = questions._question_store().get_many('rejections', ['benefit'])
    attempts = []
    progress = []

    def interrupted(*args, **kwargs):
        attempts.append(True)
        raise error

    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: pytest.fail('unexpected real request'))
    if stage == 'generate':
        monkeypatch.setattr(questions, 'generate_audited_and_persist', interrupted)
        invoke = lambda: web.generate_gaokao_question_batches(
            [{**source, 'english': f'word-{index}'} for index in range(11)],
            progress=lambda *args: progress.append(args),
        )
    else:
        monkeypatch.setattr(questions, 'audit_generation_candidate_pools', interrupted)
        invoke = lambda: web.audit_gaokao_candidate_pool_batches(
            {'benefit': pool}, progress=lambda *args: progress.append(args),
        )

    with pytest.raises(type(error)) as captured:
        invoke()

    assert captured.value is error
    assert attempts == [True]
    assert progress == []
    assert questions.failure_records() == previous_failures
    assert questions._question_store().get_many('rejections', ['benefit']) == previous_rejections
    assert questions._question_store().get('candidates', 'benefit') is not None


def test_audit_wrapper_preserves_incompatible_candidate_without_request(monkeypatch, tmp_path):
    _use_private_question_bank(monkeypatch, tmp_path)
    questions = web.gaokao_questions
    pool = questions.candidate_pool_from_published(_semantic_source(), _semantic_record())
    questions.persist_candidate_pool_result({'benefit': pool}, {})
    original = questions._question_store().get('candidates', 'benefit')
    source = {**_semantic_source(), 'chinese': 'v. 获益', 'pos': 'v', 'source_hash': 'changed'}
    monkeypatch.setattr(web, '_current_gaokao_source', lambda key: source)
    monkeypatch.setattr(web, '_deepseek_chat', lambda *args, **kwargs: pytest.fail('incompatible history must stay offline'))

    result = web.audit_gaokao_candidate_pool_batches({'benefit': pool})

    assert result['approved'] == result['retry'] == 0
    assert result['rejected_words'] == ['benefit']
    saved = questions._question_store().get('candidates', 'benefit')
    assert saved == {**original, 'manual_review_required': True}
    failure = questions.failure_records()['benefit']
    assert failure['generated_content_retained'] is True
    assert failure['manual_review_required'] is True


@pytest.mark.parametrize('failure_kind', ['peak', 'configuration', 'transport'])
def test_background_audit_stops_requests_and_preserves_candidate_attempts(
    monkeypatch, tmp_path, failure_kind,
):
    _use_private_question_bank(monkeypatch, tmp_path)
    questions = web.gaokao_questions
    source = _semantic_source()
    pool = questions.candidate_pool_from_published(source, _semantic_record())
    questions.persist_candidate_pool_result({'benefit': pool}, {})
    previous_failures = questions.failure_records()
    monkeypatch.setattr(web, '_gaokao_auto_backfill_settings', lambda: {
        **_auto_backfill_settings(), 'trigger_words': 1,
    })
    monkeypatch.setattr(web, 'get_deepseek_api_key', lambda: 'test-key')
    monkeypatch.setattr(web, 'gaokao_question_sources', lambda level='': [source])
    monkeypatch.setattr(web.gaokao_backfill, 'GENERATION_LOCK_FILE', tmp_path / '.job.lock')
    monkeypatch.setattr(web.gaokao_backfill, 'AUTO_STATE_FILE', tmp_path / 'state.json')
    states = iter([True, True, False])
    monkeypatch.setattr(
        web.gaokao_backfill, 'is_deepseek_off_peak',
        lambda now=None: next(states) if failure_kind == 'peak' else True,
    )
    calls = []

    def chat(*args, **kwargs):
        calls.append(True)
        if failure_kind != 'peak':
            raise web.deepseek_policy.DeepSeekRequestError(failure_kind, 'test service failure')
        return 'first stage completed'

    def audit(pools, chat, **kwargs):
        chat([], 100)
        chat([], 100)
        pytest.fail('second request must not finish')

    monkeypatch.setattr(web, '_deepseek_chat', chat)
    monkeypatch.setattr(questions, 'audit_generation_candidate_pools', audit)

    result = web._run_gaokao_auto_backfill_once(datetime.now(timezone.utc))

    expected_status = 'paused' if failure_kind == 'peak' else 'service_error'
    assert result['status'] == expected_status
    assert web.gaokao_backfill.load_auto_state()['status'] == expected_status
    assert calls == [True]
    assert questions.failure_records() == previous_failures
    assert questions._question_store().get('candidates', 'benefit') is not None
