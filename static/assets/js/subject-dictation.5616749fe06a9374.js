(function () {
    'use strict';

    const el = (id) => document.getElementById(id);
    if (!el('dictation-panel')) return;
    const PREFIX = '/subjects/chinese/dictation';
    const VOICE_KEY = 'itorange-chinese-dictation-voice';
    const portal = () => window.subjectPortal;
    const session = () => portal()?.getSession() || {};
    const learner = () => {
        const account = session();
        return account.account?.is_parent ? account.account.child_username : account.account?.username || account.username;
    };
    const request = (path, options) => portal().apiRequest(PREFIX + path, options);
    const cloneSources = (sources) => (sources || []).map((source) => ({ book_id: source.book_id,
        lesson_id: source.lesson_id, title: source.title, number: source.number }));
    const cloneWords = (words) => words.map((word) => ({ text: word.text, spoken_text: word.spoken_text || word.text,
        ...(word.sources ? { sources: cloneSources(word.sources) } : {}) }));
    let generation = 0, requestSequence = 0, lessonSequence = 0, answerSequence = 0, viewSequence = 0;
    let boundStudent = '', boundToken = '', active = false, loaded = false, loading = false, saving = false;
    let books = [], lessons = [], summaries = new Map(), expandedUnits = new Set();
    let bookId = '', lesson = null, wordlist = null, raw = '', conflict = null;
    let practiceSelections = new Map();
    let run = null, voices = [], speechEpoch = 0, speaking = false, speechMode = '', utterance = null;
    let repeatTimer = null, watchdog = null, suppressSpaceUp = false;
    let homeMode = 'lessons', mistakeItems = [], mistakeSelections = new Set(), mistakeExpanded = new Set();
    let mistakeLoading = false, mistakeLoaded = false, mistakeDeleting = false, mistakeSequence = 0;
    let mistakeStatus = '', mistakeStatusError = false;
    const blankDirectAdd = () => ({ open: false, loading: false, saving: false, book: '', ctx: null,
        lists: [], lessonId: '', selected: new Set(), status: '', error: false });
    let directAdd = blankDirectAdd();
    let voicePreference = null, voiceStorageReady = true, pronunciationEdit = null, pronunciationDrafts = new Map();
    let audioCapabilities = { kokoro: false, prepare: false }, capabilitiesPromise = null, capabilitiesSequence = 0;
    let prepareSnapshot = [], prepareInFlight = '', lastPrepared = '', lastPreparedAt = 0;
    let audioFetch = null, playerAudio = null, audioUrl = '', fetchTimer = null, capabilityFetch = null, capabilityTimer = null;
    const backgroundRequests = new Set();

    async function backgroundRequest(path, options = {}) {
        const controller = new AbortController(); backgroundRequests.add(controller);
        try { return await request(path, { ...options, signal: controller.signal }); }
        finally { backgroundRequests.delete(controller); }
    }
    function cancelBackgroundRequests() { for (const controller of backgroundRequests) controller.abort(); backgroundRequests.clear(); }
    function prepareAudio(words) {
        const texts = Array.from(new Set(words.map(playbackText).filter((text) => typeof text === 'string' && text.trim()))).slice(0, 200);
        prepareSnapshot = texts;
        if (!active || !current(capture()) || !texts.length) return;
        void checkAudioCapabilities();
    }
    function submitAudioPreparation() {
        const texts = prepareSnapshot.slice();
        if (!active || !current(capture()) || !audioCapabilities.prepare || !texts.length) return;
        const signature = JSON.stringify(texts);
        if (prepareInFlight === signature || lastPrepared === signature && Date.now() - lastPreparedAt < 5000) return;
        const ctx = capture(); prepareInFlight = signature;
        void backgroundRequest('/audio/prepare', { method: 'POST', body: { texts } }).then(() => {
            if (!current(ctx)) return;
            lastPrepared = signature; lastPreparedAt = Date.now();
        }).catch(() => { /* Preparation never changes saved work or starts playback. */ }).finally(() => {
            if (current(ctx) && prepareInFlight === signature) prepareInFlight = '';
        });
    }
    function checkAudioCapabilities() {
        if (!current(capture())) return Promise.resolve(null);
        if (capabilitiesPromise) return capabilitiesPromise;
        const ctx = capture(), sequence = ++capabilitiesSequence;
        const pending = backgroundRequest('/audio/capabilities').then((result) => {
            if (!current(ctx) || sequence !== capabilitiesSequence) return null;
            audioCapabilities = { kokoro: result?.kokoro === true, prepare: result?.prepare === true };
            if (active) {
                detectVoices();
                submitAudioPreparation();
            }
            return audioCapabilities;
        }).catch(() => {
            if (current(ctx) && sequence === capabilitiesSequence) audioCapabilities = { kokoro: false, prepare: false };
            return null;
        }).finally(() => { if (current(ctx) && capabilitiesPromise === pending) capabilitiesPromise = null; });
        capabilitiesPromise = pending;
        return pending;
    }

    function sourceName(source) { return `${source.number ? `第${source.number}课 ` : ''}${source.title || '我的课文'}`; }
    function sourceKey(source, word) { return JSON.stringify([source.book_id, source.lesson_id, word.text, word.spoken_text || word.text]); }
    function mergeRunWords(words) {
        const merged = new Map();
        for (const word of words) {
            const key = JSON.stringify([word.text, word.spoken_text || word.text]);
            if (!merged.has(key)) merged.set(key, { text: word.text, spoken_text: word.spoken_text || word.text, sources: [] });
            const target = merged.get(key);
            for (const source of cloneSources(word.sources)) {
                if (!target.sources.some((item) => item.book_id === source.book_id && item.lesson_id === source.lesson_id)) target.sources.push(source);
            }
        }
        return Array.from(merged.values());
    }
    function mistakeRunWords() {
        return mergeRunWords(mistakeItems.filter((item) => mistakeSelections.has(item.lesson_id)).flatMap((item) =>
            item.words.map((word) => ({ text: word.text, spoken_text: word.spoken_text || word.text,
                sources: [{ book_id: item.book_id, lesson_id: item.lesson_id, title: item.lesson.title, number: item.lesson.number }] }))));
    }
    function setMistakeStatus(text, error = false) {
        mistakeStatus = text; mistakeStatusError = error;
        el('dictation-mistakes-status').textContent = text;
        el('dictation-mistakes-status').classList.toggle('dictation-status-error', error);
    }
    function renderMode() {
        el('dictation-mode-lessons').setAttribute('aria-pressed', String(homeMode === 'lessons'));
        el('dictation-mode-mistakes').setAttribute('aria-pressed', String(homeMode === 'mistakes'));
        el('dictation-lesson-workspace').hidden = homeMode !== 'lessons';
        el('dictation-mistakes-home').hidden = homeMode !== 'mistakes';
    }

    function node(tag, text = '', className = '') {
        const result = document.createElement(tag);
        if (text) result.textContent = text;
        if (className) result.className = className;
        return result;
    }
    function message(text = '', error = false) {
        const target = el('dictation-message');
        target.textContent = text;
        target.hidden = !text;
        target.classList.toggle('feedback-error', error);
        target.classList.toggle('feedback-status', !error);
    }
    function stateLabel(text) { el('dictation-save-state').textContent = text; }
    function capture(scoped = false) {
        return { generation, token: boundToken, student: boundStudent,
            book: scoped ? bookId : null, lesson: scoped ? lesson?.id : null };
    }
    function current(ctx) {
        return ctx.generation === generation && ctx.token === boundToken && ctx.student === boundStudent
            && ctx.token === session().token && ctx.student === learner() && session().subject === 'chinese'
            && (ctx.book === null || ctx.book === bookId) && (ctx.lesson === null || ctx.lesson === lesson?.id);
    }
    function signedIn() {
        return !!session().token && !!learner() && session().subject === 'chinese';
    }
    function backupKey(student = boundStudent, book = bookId, id = lesson?.id) {
        return `itorange-dictation-draft:${student}:${book}:${id}`;
    }
    function normalized(text) { return String(text).normalize('NFC').trim().replace(/\s+/gu, ' '); }
    // Keep the annotated input in spoken_text for editing. Only synthesize the proxy characters.
    let pinyinReadings;
    const pinyinBases = new Set();
    function annotatedReading(value, strict = false) {
        if (!/[（(]/u.test(value)) return { text: value, audio: value, notes: [] };
        const notes = [];
        let text = '', audio = '', start = 0;
        const annotation = /(\p{Script=Han})(?:\(([\p{Script=Latin}:0-9０-９]+)\)|（([\p{Script=Latin}:0-9０-９]+)）)/gu;
        for (const match of value.matchAll(annotation)) {
            const char = match[1], tag = (match[2] || match[3]).normalize('NFKC').toLowerCase();
            if (!/^[a-zü:]+[0-9]+$/u.test(tag) && !/^[a-zü]*[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜńňǹḿ][a-zü]*$/u.test(tag)) continue;
            if (!window.subjectPinyinData) {
                if (!strict) continue;
                throw new Error('注音表未载入，请刷新页面后重试。');
            }
            if (!pinyinReadings) {
                pinyinReadings = new Map();
                for (const [key, entry] of Object.entries(window.subjectPinyinData)) {
                    pinyinReadings.set(key, entry);
                    pinyinReadings.set(entry[0], entry);
                    pinyinBases.add(key.slice(0, -1));
                }
            }
            const key = tag.replace(/ü|u:/u, 'v').replace(/0$/u, '5');
            const base = key.replace(/\d+$/u, '');
            // Keep labels such as (Unit2) and (2026) literal. Never reject a saved legacy hint on load.
            if (/\d$/u.test(key) && (!pinyinBases.has(base) || /^[A-Z]\d+$/u.test(match[2] || match[3]))) continue;
            const reading = pinyinReadings.get(key) || pinyinReadings.get(tag);
            if (!reading || !reading[2].includes(char)) {
                if (!strict) continue;
                const choices = Object.entries(window.subjectPinyinData)
                    .filter(([, entry]) => entry[2].includes(char));
                const related = choices.filter(([name]) => name.slice(0, -1) === base);
                const examples = (related.length ? related : choices).slice(0, 4)
                    .map(([name, entry]) => entry[0] + ' (' + name + ')').join('、');
                throw new Error('“' + char + '”没有匹配的读音 ' + tag + '。' + (examples ? '可用 ' + examples + '。' : '可改用“原文｜朗读内容”。'));
            }
            const [marked, proxy] = reading;
            const prefix = value.slice(start, match.index);
            text += prefix + char;
            audio += prefix + (proxy || char);
            notes.push(char + ' ' + marked + (!proxy ? '（按原字朗读）' : ''));
            start = match.index + match[0].length;
        }
        return { text: text + value.slice(start), audio: audio + value.slice(start), notes };
    }
    function playbackText(word) {
        if (!word.spoken_text || word.spoken_text === word.text) return word.text;
        return annotatedReading(word.spoken_text).audio;
    }
    function readingLabel(word) {
        const reading = annotatedReading(word.spoken_text);
        return reading.notes.length && reading.text === word.text ? reading.notes.join(' · ') : '朗读：' + word.spoken_text;
    }
    function splitDictationLine(line) {
        const items = [];
        let start = 0;
        // Keep punctuation and closing quotes with each sentence. Only plain lists use word separators.
        for (const end of line.matchAll(/(?:[。！？!?]+|[.．…](?=\s|$))[”’」』）】》"')\]]*/gu)) {
            const next = end.index + end[0].length;
            items.push(line.slice(start, next).trim());
            start = next;
        }
        return items.concat(line.slice(start).split(/[\s,，、;；]+/u).filter(Boolean));
    }
    function formatWords(words) {
        return words.map(({ text, spoken_text }) => {
            if (spoken_text && spoken_text !== text) {
                if (isInlineReading(text, spoken_text)) return spoken_text;
                return `${text}｜${spoken_text}`;
            }
            // Keep previously saved phrases that would otherwise be split on reload.
            const items = splitDictationLine(text);
            return items.length === 1 && items[0] === text ? text : `${text}｜`;
        }).join('\n');
    }
    function isInlineReading(text, spoken) {
        if (!spoken || spoken === text || !/[（(]/u.test(spoken)) return false;
        const parts = splitDictationLine(spoken);
        return parts.length === 1 && parts[0] === spoken && annotatedReading(spoken).text === text;
    }
    function parseWords(value) {
        if (value.length > 25000) throw new Error('词表内容过长，请控制在 25000 个字符以内。');
        const entries = [], seen = new Set();
        const aliases = new Map((wordlist?.words || []).map((word) => [word.text, word.spoken_text || word.text]));
        let duplicates = 0;
        function add(text, spoken, explicit = false) {
            text = normalized(text);
            spoken = normalized(spoken || '');
            if (!text && !explicit) return;
            const written = annotatedReading(text, !aliases.has(text));
            if (written.notes.length) {
                if (spoken) throw new Error('已在原文里注音，请删除竖线及后面的朗读内容，或只在竖线右侧注音。');
                spoken = text;
                text = written.text;
            } else if (spoken) {
                annotatedReading(spoken, aliases.get(text) !== spoken);
            } else if (!explicit && !isInlineReading(text, aliases.get(text))) {
                spoken = aliases.get(text);
            }
            spoken = spoken || text;
            if (!text || Array.from(text).length > 40) throw new Error('每条默写内容须为 1～40 个字符，请检查输入。');
            if (/[\p{Cc}\p{Cf}\p{Cs}]/u.test(text + spoken)) throw new Error('词语中不能包含控制字符或不可见字符。');
            if (!/[\p{L}\p{N}]/u.test(text)) throw new Error('词语中至少需要一个汉字、字母或数字。');
            if (Array.from(spoken).length > 100) throw new Error('每个朗读提示最多 100 个字符，请缩短提示。');
            if (seen.has(text)) { duplicates += 1; return; }
            seen.add(text);
            entries.push({ text, spoken_text: spoken });
        }
        for (const line of value.split(/\r?\n|\r/u)) {
            const separator = line.search(/[|｜]/u);
            if (separator >= 0) add(line.slice(0, separator), line.slice(separator + 1), true);
            else for (const item of splitDictationLine(line)) add(item);
        }
        if (entries.length > 200) throw new Error('每课最多保存 200 条默写内容，请分课整理。');
        return { words: entries, duplicates };
    }
    function unchanged(words) {
        return !!wordlist && JSON.stringify(words) === JSON.stringify(cloneWords(wordlist.words || []));
    }
    function practiceSelection(words) {
        const key = JSON.stringify([bookId, lesson?.id]);
        if (!practiceSelections.has(key)) practiceSelections.set(key, new Map());
        const choices = practiceSelections.get(key), present = new Set(words.map((word) => word.text));
        for (const text of choices.keys()) if (!present.has(text)) choices.delete(text);
        for (const word of words) if (!choices.has(word.text)) choices.set(word.text, true);
        return choices;
    }
    function selectedPracticeWords(words) {
        const choices = practiceSelection(words);
        return words.filter((word) => choices.get(word.text));
    }
    function renderPracticeControls() {
        const blocked = loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || !!conflict || !wordlist;
        let words = [], valid = true;
        try { words = wordlist ? parseWords(raw).words : []; } catch (_) { valid = false; }
        const count = valid && wordlist ? selectedPracticeWords(words).length : 0;
        el('dictation-selection-count').textContent = valid ? `已选 ${count} / ${words.length} 条` : '请先修正词表内容';
        el('dictation-select-all').disabled = blocked || !valid || !words.length;
        el('dictation-clear-selection').disabled = blocked || !valid || !count;
        const cannotStart = blocked || !valid || !count;
        el('dictation-start-selected').disabled = cannotStart;
        el('dictation-start-flashcards').disabled = cannotStart;
        el('dictation-start').disabled = cannotStart;
        for (const input of el('dictation-word-preview').querySelectorAll('input[data-action="select-word"]')) input.disabled = blocked;
    }
    function removeBackup() {
        if (!boundStudent || !bookId || !lesson) return;
        try { localStorage.removeItem(backupKey()); } catch (_) { /* Cloud saving still works without local storage. */ }
    }
    function preserveDraft() {
        if (!boundStudent || !bookId || !lesson || !wordlist) return;
        try {
            if (!conflict && unchanged(parseWords(raw).words)) { removeBackup(); return; }
        } catch (_) { /* Invalid input must remain recoverable too. */ }
        try {
            localStorage.setItem(backupKey(), JSON.stringify({ student: boundStudent, book_id: bookId,
                lesson_id: lesson.id, raw, base_revision: conflict?.baseRevision ?? wordlist.revision }));
        } catch (_) { stateLabel('本机空间不足，请及时保存词表'); }
    }
    function restoreDraft() {
        try {
            const draft = JSON.parse(localStorage.getItem(backupKey()) || 'null');
            if (!draft || draft.student !== boundStudent || draft.book_id !== bookId || draft.lesson_id !== lesson.id
                || typeof draft.raw !== 'string' || draft.raw.length > 25000 || !Number.isSafeInteger(draft.base_revision)
                || draft.base_revision < 0) return;
            if (draft.raw === formatWords(wordlist.words || [])) { removeBackup(); return; }
            raw = draft.raw;
            if (draft.base_revision !== wordlist.revision) {
                conflict = { localRaw: raw, baseRevision: draft.base_revision, cloud: wordlist };
                message('这课的云端词表已更新。本机未保存的内容已保留，请先复制并对照。', true);
                stateLabel('本机内容已保留，等待对照');
            } else {
                stateLabel('已恢复本机未保存词表');
                message('已恢复本机尚未保存的词语，确认后点击保存。');
            }
        } catch (_) { /* A corrupt optional backup must never replace the cloud list. */ }
    }
    function renderResume() {
        el('dictation-resume-banner').hidden = !run;
        el('dictation-end-run').hidden = !run || run.completed;
        el('dictation-end-run').textContent = run?.flashcards ? '结束复习' : '结束并对照';
        if (run?.flashcards) {
            el('dictation-resume').textContent = run.completed ? '查看上次复习' : '继续闪卡复习';
            el('dictation-resume-label').textContent = run.completed ? '上一轮闪卡复习已结束。'
                : `闪卡复习 · 第 ${run.index + 1} 个／共 ${run.words.length} 个`;
            return;
        }
        el('dictation-resume').textContent = run?.completed ? '返回上次对照' : '继续这次默写';
        if (run) el('dictation-resume-label').textContent = run.completed ? '上一轮已经结束，可以继续对照、保存错词或重练。'
            : `还有一轮默写未结束：第 ${run.index + 1} 个／共 ${run.words.length} 个。`;
    }
    function focusPracticeTitle(view) {
        const title = el(`dictation-${view}-title`);
        title.focus({ preventScroll: true });
        title.scrollIntoView?.({ block: 'start' });
    }
    function showView(name) {
        viewSequence += 1;
        if (name !== 'player') {
            clearAnswer();
            el('dictation-flashcard-word').hidden = true;
            el('dictation-flashcard-word').textContent = '';
            el('dictation-flashcard-add').hidden = true;
            el('dictation-flashcard-error').hidden = true;
            el('dictation-flashcard-error').textContent = '';
        }
        el('dictation-home').hidden = name !== 'home';
        el('dictation-player').hidden = name !== 'player';
        el('dictation-finish').hidden = name !== 'finish';
        if (name === 'home') renderResume();
    }
    function renderControls() {
        const blocked = loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving;
        el('dictation-book').disabled = blocked || mistakeLoading || mistakeDeleting;
        el('dictation-mode-lessons').disabled = blocked;
        el('dictation-mode-mistakes').disabled = blocked;
        el('dictation-add-lesson').disabled = blocked;
        el('dictation-custom-title').disabled = blocked;
        el('dictation-custom-number').disabled = blocked;
        for (const button of el('dictation-lessons').querySelectorAll('button')) button.disabled = blocked;
        el('dictation-words').disabled = blocked || !!conflict;
        el('dictation-save').disabled = blocked || !!conflict || !wordlist;
        el('dictation-start').disabled = blocked || !!conflict || !wordlist;
        el('dictation-conflict').hidden = !conflict;
        el('dictation-keep-cloud').disabled = saving || loading;
        el('dictation-confirm-cloud').disabled = saving || loading;
        for (const control of el('dictation-panel').querySelectorAll('[data-pronunciation-control]')) control.disabled = blocked || !!conflict;
        renderPracticeControls();
        renderMistakeControls();
    }
    function editKey(edit) { return JSON.stringify([edit.kind, edit.book, edit.lessonId, edit.text]); }
    function editCurrent(edit) { return pronunciationEdit === edit && current(edit.ctx) && edit.book === bookId; }
    function pronunciationValue(value) {
        if (typeof value !== 'string' || /[|｜\r\n\u2028\u2029\p{Cc}\p{Cf}\p{Cs}]/u.test(value)) throw new Error('朗读内容不能包含换行、竖线或隐藏控制字符。');
        const result = normalized(value);
        if (!result || Array.from(result).length > 100) throw new Error('朗读内容须为 1～100 个字符。');
        annotatedReading(result, true);
        return result;
    }
    function beginPronunciation(word, kind, source = null) {
        if (!active || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict || !current(capture())) return;
        const edit = { kind, text: word.text, value: word.spoken_text || word.text, book: bookId,
            lessonId: kind === 'wordlist' ? lesson?.id : source.lesson_id, ctx: capture(kind === 'wordlist'), status: '', error: false, rawApplied: false };
        edit.value = pronunciationDrafts.get(editKey(edit)) ?? edit.value;
        pronunciationEdit = edit;
        renderWords(); renderMistakes(); renderControls();
        el('dictation-pronunciation-input')?.focus();
    }
    function pronunciationButton(word, kind, source = null) {
        const button = node('button', '', 'dictation-card-action dictation-card-action-edit');
        button.type = 'button';
        button.setAttribute('title', '修正读音');
        button.setAttribute('aria-label', `修正“${word.text}”的读音`);
        button.setAttribute('data-pronunciation-control', '');
        button.disabled = loading || saving || mistakeDeleting || !!conflict;
        button.dataset.pronunciationKind = kind; button.dataset.word = word.text;
        button.dataset.lessonId = kind === 'wordlist' ? lesson?.id || '' : source.lesson_id;
        button.addEventListener('click', () => beginPronunciation(word, kind, source));
        return button;
    }
    function pronunciationForm(word, kind, source = null) {
        const edit = pronunciationEdit;
        if (!edit || edit.kind !== kind || edit.text !== word.text || !editCurrent(edit)
                || edit.lessonId !== (kind === 'wordlist' ? lesson?.id : source.lesson_id)) return null;
        const form = node('div', '', 'dictation-pronunciation-editor');
        form.setAttribute('role', 'group'); form.setAttribute('aria-label', `修正“${word.text}”的朗读内容`);
        form.dataset.pronunciationKind = kind; form.dataset.word = word.text; form.dataset.lessonId = edit.lessonId;
        form.appendChild(node('p', `默写原词：${word.text}（保持不变）`, 'dictation-pronunciation-original'));
        form.appendChild(node('p', kind === 'wordlist' ? '保存读音会同时保存当前整份可解析词表。' : '只修改本课错题的读音，原词表和其他课不变。', 'dictation-note'));
        const label = node('label', '朗读内容（最多 100 字）'); label.setAttribute('for', 'dictation-pronunciation-input');
        const input = node('input', '', 'dictation-pronunciation-input'); input.type = 'text'; input.id = 'dictation-pronunciation-input';
        input.maxLength = 200; input.value = edit.value; input.setAttribute('data-pronunciation-control', '');
        input.disabled = loading || saving || mistakeDeleting || !!conflict;
        const feedback = node('p', edit.status, 'dictation-pronunciation-feedback'); feedback.setAttribute('role', 'status'); feedback.setAttribute('aria-live', 'polite');
        feedback.classList.toggle('dictation-status-error', edit.error);
        function attached() { return editCurrent(edit) && el('dictation-panel').contains(form); }
        function report(text, error = false) {
            edit.status = text; edit.error = error; feedback.textContent = text; feedback.classList.toggle('dictation-status-error', error);
        }
        input.addEventListener('input', () => {
            if (!attached() || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict) return;
            edit.value = input.value; pronunciationDrafts.set(editKey(edit), edit.value); report('');
        });
        input.addEventListener('paste', (event) => {
            const pasted = event.clipboardData?.getData('text') || '';
            if (/[|｜\r\n\u2028\u2029\p{Cc}\p{Cf}\p{Cs}]/u.test(pasted)) { event.preventDefault(); report('请使用单行朗读内容，不含竖线或隐藏控制字符。', true); }
        });
        const actions = node('div', '', 'dictation-pronunciation-actions');
        for (const [action, text] of [['preview', '试听当前读音'], ['save', edit.error ? '重试保存读音' : '保存读音'], ['reset', '恢复原文'], ['cancel', '取消']]) {
            const button = node('button', text, 'dictation-button' + (action === 'save' ? '' : ' dictation-button-light'));
            button.type = 'button'; button.dataset.action = action; button.setAttribute('data-pronunciation-control', '');
            button.disabled = loading || saving || mistakeDeleting || !!conflict;
            button.addEventListener('click', () => {
                if (!attached() || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict) return;
                if (action === 'cancel') {
                    pronunciationDrafts.delete(editKey(edit)); pronunciationEdit = null; stopSpeech(); renderWords(); renderMistakes(); renderControls();
                    if (edit.rawApplied) message('读音草稿仍保留在词表中，可点击“保存词表”继续保存。');
                    else message();
                    return;
                }
                try {
                    const value = pronunciationValue(action === 'reset' ? word.text : input.value);
                    edit.value = value; pronunciationDrafts.set(editKey(edit), value);
                    if (action === 'preview') { speakWords({ text: word.text, spoken_text: value }, 1, 'preview'); return; }
                    return commitPronunciation(edit, value);
                } catch (error) { report(error.message, true); }
            });
            actions.appendChild(button);
        }
        form.append(label, input, feedback, actions); return form;
    }
    async function commitPronunciation(edit, spoken) {
        if (!editCurrent(edit) || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict) return;
        stopSpeech(); edit.value = spoken; edit.status = '正在保存读音…'; edit.error = false;
        if (edit.kind === 'wordlist') {
            try {
                const words = parseWords(raw).words;
                if (!words.some((word) => word.text === edit.text)) throw new Error('这个词已不在当前词表中，请重新选择。');
                const next = words.map((word) => word.text === edit.text ? { ...word, spoken_text: spoken } : word);
                const savedAliases = new Map((wordlist?.words || []).map((word) => [word.text, word.spoken_text || word.text]));
                const encoded = next.map((word) => word.spoken_text === word.text && savedAliases.get(word.text) && savedAliases.get(word.text) !== word.text
                    ? `${word.text}｜${word.spoken_text}` : formatWords([word])).join('\n');
                if (JSON.stringify(parseWords(encoded).words) !== JSON.stringify(next)) throw new Error('这份内容无法安全保存为词表格式，请先检查分隔符。');
                raw = encoded; edit.rawApplied = true; el('dictation-words').value = raw; preserveDraft(); renderWords();
                const saved = await save();
                if (!editCurrent(edit)) return;
                if (saved) { pronunciationDrafts.delete(editKey(edit)); pronunciationEdit = null; }
                else { edit.error = true; edit.status = conflict ? '词表已有更新，修正稿已保留。请先复制本机词表，再对照云端。' : '未能保存读音，修正稿已保留，请重试。'; }
            } catch (error) { if (editCurrent(edit)) { edit.error = true; edit.status = error.message; } }
            if (current(edit.ctx)) { renderWords(); renderControls(); }
            return;
        }
        mistakeDeleting = true; renderMistakes(); renderControls();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { items: [{ book_id: edit.book, lesson_id: edit.lessonId,
                words: [{ text: edit.text, spoken_text: spoken }] }] } });
            if (!editCurrent(edit)) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count) || result.added_count < 0 || result.existing_count < 0
                    || result.added_count + result.existing_count !== 1) throw new Error('保存结果未确认，请重试。');
            mistakeItems = mistakeItems.map((group) => group.lesson_id === edit.lessonId ? { ...group, words: group.words.map((word) =>
                word.text === edit.text ? { ...word, spoken_text: spoken } : word) } : group);
            pronunciationDrafts.delete(editKey(edit)); pronunciationEdit = null;
            message('本课错题的读音已保存。原词表和已经开始的默写保持各自的读音。');
            prepareAudio([{ text: edit.text, spoken_text: spoken }]);
        } catch (error) { if (editCurrent(edit)) { edit.error = true; edit.status = `${error.message || '未能保存读音。'} 当前修正内容仍保留在这里，请重试。`; } }
        finally { if (current(edit.ctx) && bookId === edit.book) { mistakeDeleting = false; renderMistakes(); renderControls(); } }
    }
    function renderWords() {
        const container = el('dictation-word-preview');
        container.replaceChildren();
        try {
            const result = parseWords(raw);
            const choices = wordlist ? practiceSelection(result.words) : new Map();
            if (pronunciationEdit?.kind === 'wordlist' && (!editCurrent(pronunciationEdit) || !result.words.some((word) => word.text === pronunciationEdit.text))) pronunciationEdit = null;
            el('dictation-word-count').textContent = `共 ${result.words.length} 条${result.duplicates ? `，已合并 ${result.duplicates} 个重复项` : ''} · 每课最多 200 条`;
            for (const word of result.words) {
                const ctx = capture(true);
                const chip = node('div', '', 'dictation-word-chip');
                const choice = node('label', '', 'dictation-word-choice');
                const checkbox = node('input'); checkbox.type = 'checkbox';
                checkbox.dataset.action = 'select-word'; checkbox.dataset.word = word.text;
                checkbox.checked = choices.get(word.text);
                checkbox.setAttribute('aria-label', `默写 ${word.text}`);
                const label = node('span', word.text);
                if (word.text.length > 6) label.classList.add('study-phrase');
                if (word.spoken_text !== word.text) label.appendChild(node('small', readingLabel(word)));
                choice.append(checkbox, label);
                checkbox.addEventListener('change', () => {
                    if (!active || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict || !current(ctx) || !container.contains(chip)) return;
                    practiceSelection(parseWords(raw).words).set(word.text, checkbox.checked); renderPracticeControls();
                });
                const play = node('button', '', 'dictation-card-action dictation-card-action-play');
                play.type = 'button';
                play.setAttribute('title', '试听');
                play.setAttribute('aria-label', `试听 ${word.text}`);
                play.addEventListener('click', () => {
                    if (!active || loading || saving || !signedIn()) return;
                    speakWords(word, 1, 'preview');
                });
                chip.append(choice, play, pronunciationButton(word, 'wordlist'));
                const form = pronunciationForm(word, 'wordlist');
                if (form) { chip.classList.add('dictation-word-chip-editing'); chip.appendChild(form); }
                container.appendChild(chip);
            }
        } catch (error) { el('dictation-word-count').textContent = error.message; }
        renderPracticeControls();
    }
    function renderDirectory() {
        const container = el('dictation-lessons');
        for (const details of container.querySelectorAll('details')) {
            const key = details.dataset.unit;
            if (details.open) expandedUnits.add(key); else expandedUnits.delete(key);
        }
        container.replaceChildren();
        const groups = new Map();
        for (const item of lessons) {
            const group = item.custom ? '我的补充课文' : item.unit || '课文目录';
            if (!groups.has(group)) groups.set(group, []);
            groups.get(group).push(item);
        }
        for (const [unit, items] of groups) {
            const details = node('details', '', 'dictation-unit');
            const unitKey = `${bookId}:${unit}`;
            details.dataset.unit = unitKey;
            details.open = expandedUnits.has(unitKey);
            const summary = node('summary', unit);
            summary.appendChild(node('span', `${items.length} 项`));
            details.appendChild(summary);
            for (const item of items) {
                const button = node('button', '', 'dictation-lesson');
                button.type = 'button';
                const title = `${item.number ? `${item.number} ` : ''}${item.title}`;
                button.setAttribute('aria-label', item.number ? `第${item.number}课 ${item.title}` : item.title);
                button.setAttribute('aria-pressed', String(lesson?.id === item.id));
                button.appendChild(node('span', title));
                const count = summaries.get(item.id)?.word_count || 0;
                button.appendChild(node('small', count ? `${count} 词` : '待录入'));
                button.addEventListener('click', () => selectLesson(item));
                details.appendChild(button);
            }
            container.appendChild(details);
        }
        renderControls();
    }
    function renderEditor() {
        el('dictation-select-prompt').hidden = !!wordlist;
        el('dictation-editor').hidden = !wordlist;
        el('dictation-lesson-title').textContent = lesson ? `${lesson.number ? `${lesson.number} ` : ''}${lesson.title}` : '';
        el('dictation-words').value = raw;
        el('dictation-cloud-preview').hidden = true;
        el('dictation-cloud-preview').textContent = '';
        el('dictation-discard-confirm').hidden = true;
        renderWords();
        renderControls();
    }
    function renderMistakeControls() {
        const blocked = loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving;
        const selected = mistakeItems.filter((item) => mistakeSelections.has(item.lesson_id));
        const count = mistakeRunWords().length;
        el('dictation-mistakes-refresh').disabled = blocked || !bookId;
        el('dictation-mistakes-select-all').disabled = blocked || !mistakeItems.length;
        el('dictation-mistakes-clear-selection').disabled = blocked || !selected.length;
        el('dictation-mistakes-start').disabled = blocked || !mistakeLoaded || !count;
        el('dictation-mistakes-selection').textContent = `已选 ${selected.length} 篇课文，共 ${count} 个朗读词语（相同词语与读法合并）`;
        for (const input of el('dictation-mistakes-groups').querySelectorAll('input')) input.disabled = blocked || !!conflict && input.getAttribute('data-pronunciation-control') !== null;
        for (const button of el('dictation-mistakes-groups').querySelectorAll('button')) button.disabled = blocked || !!conflict && button.getAttribute('data-pronunciation-control') !== null;
        renderDirectAddControls();
    }
    function currentDirectAdd(target) {
        return target === directAdd && target.open && active && homeMode === 'mistakes'
            && target.book === bookId && current(target.ctx);
    }
    function directAddExisting(target) {
        return new Set(mistakeItems.filter((item) => item.book_id === target.book && item.lesson_id === target.lessonId)
            .flatMap((item) => item.words.map((word) => word.text)));
    }
    function readMistakeRows(result, requestedBook) {
        if (!Array.isArray(result.items) || result.items.some((item) => item.book_id !== requestedBook || !item.lesson?.id || !Array.isArray(item.words))) throw new Error('错题本读取结果不完整，请刷新后重试。');
        return result.items.filter((item) => item.words.length).map((item) => ({ ...item, lesson: { ...item.lesson }, words: cloneWords(item.words) }));
    }
    function synchronizeMistakes(items) {
        mistakeItems = items;
        mistakeSelections = new Set(Array.from(mistakeSelections).filter((id) => items.some((item) => item.lesson_id === id)));
        mistakeLoaded = true;
        setMistakeStatus(items.length ? `共 ${items.length} 篇课文，${items.reduce((sum, item) => sum + item.words.length, 0)} 条错词。展开课文可查看或移除词语。` : '');
    }
    function resetDirectAdd() {
        directAdd = blankDirectAdd();
        renderDirectAdd();
    }
    function renderDirectAddControls() {
        const blocked = loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving;
        const saved = directAdd.lists.find((item) => item.lesson_id === directAdd.lessonId);
        const existing = directAddExisting(directAdd);
        const selected = (saved?.words || []).filter((word) => directAdd.selected.has(word.text) && !existing.has(word.text));
        el('dictation-mistakes-add').disabled = blocked || !bookId;
        el('dictation-mistakes-add').setAttribute('aria-expanded', String(directAdd.open));
        el('dictation-mistakes-add-panel').hidden = !directAdd.open;
        el('dictation-mistakes-add-panel').setAttribute('aria-busy', String(directAdd.loading || directAdd.saving));
        el('dictation-mistakes-add-lesson').disabled = blocked || !directAdd.lists.length;
        el('dictation-mistakes-add-select-all').disabled = blocked || !(saved?.words.some((word) => !existing.has(word.text)));
        el('dictation-mistakes-add-clear').disabled = blocked || !selected.length;
        el('dictation-mistakes-add-submit').disabled = blocked || !selected.length;
        el('dictation-mistakes-add-submit').textContent = directAdd.saving ? '正在加入…' : `加入错题本${selected.length ? `（${selected.length}）` : ''}`;
        el('dictation-mistakes-add-close').disabled = directAdd.loading || directAdd.saving;
        el('dictation-mistakes-add-status').textContent = directAdd.status || (saved
            ? `已选 ${selected.length} 个词语，共 ${saved.words.length} 个；本课已加入的词语会保留原读音。`
            : directAdd.loading ? '正在读取已保存的词表…' : '还没有已保存的词表，请先到课文目录录入并保存词语。');
        el('dictation-mistakes-add-status').classList.toggle('dictation-status-error', directAdd.error);
        for (const input of el('dictation-mistakes-add-words').querySelectorAll('input')) input.disabled = blocked || existing.has(input.value);
    }
    function renderDirectAdd() {
        const select = el('dictation-mistakes-add-lesson'), words = el('dictation-mistakes-add-words');
        select.replaceChildren(); words.replaceChildren();
        for (const saved of directAdd.lists) {
            const option = node('option', `${sourceName(saved.lesson)}（${saved.words.length} 词）`);
            option.value = saved.lesson_id; select.appendChild(option);
        }
        if (!directAdd.lists.length) {
            const option = node('option', '暂无已保存词表'); option.value = ''; select.appendChild(option);
        }
        select.value = directAdd.lessonId;
        const target = directAdd, existing = directAddExisting(target);
        const saved = target.lists.find((item) => item.lesson_id === target.lessonId);
        for (const word of saved?.words || []) {
            const label = node('label', '', 'dictation-direct-add-word');
            const input = node('input'); input.type = 'checkbox'; input.value = word.text;
            input.checked = target.selected.has(word.text) && !existing.has(word.text);
            input.setAttribute('aria-label', `将“${word.text}”加入本课错题本`);
            const text = node('span', word.text);
            if (existing.has(word.text)) { label.classList.add('is-added'); text.appendChild(node('small', '已加入')); }
            else if (word.spoken_text !== word.text) text.appendChild(node('small', readingLabel(word)));
            input.addEventListener('change', () => {
                if (!currentDirectAdd(target) || target.loading || target.saving || loading || saving || existing.has(word.text)) return;
                if (input.checked) target.selected.add(word.text); else target.selected.delete(word.text);
                target.status = ''; target.error = false; renderDirectAddControls();
            });
            label.append(input, text); words.appendChild(label);
        }
        renderDirectAddControls();
    }
    async function openDirectAdd() {
        if (!active || !bookId || homeMode !== 'mistakes' || loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !current(capture())) return;
        if (directAdd.open) { resetDirectAdd(); return; }
        const target = { ...blankDirectAdd(), open: true, loading: true, book: bookId, ctx: capture() };
        directAdd = target; renderDirectAdd(); renderControls();
        try {
            const [lists, notebook] = await Promise.all([
                backgroundRequest(`/wordlists?book_id=${encodeURIComponent(target.book)}`),
                backgroundRequest(`/mistakes?book_id=${encodeURIComponent(target.book)}`),
            ]);
            if (!currentDirectAdd(target)) return;
            if (!Array.isArray(lists.items) || lists.items.some((item) => item.book_id !== target.book || !Array.isArray(item.words))) throw new Error('已保存词表读取不完整，请关闭后重试。');
            const metadata = new Map(lessons.map((entry) => [entry.id, entry]));
            target.lists = lists.items.filter((item) => item.words.length && metadata.has(item.lesson_id))
                .map((item) => ({ ...item, lesson: { ...metadata.get(item.lesson_id) }, words: cloneWords(item.words) }));
            const order = new Map(lessons.map((entry, index) => [entry.id, index]));
            target.lists.sort((a, b) => order.get(a.lesson_id) - order.get(b.lesson_id));
            target.lessonId = target.lists.find((item) => item.lesson_id === lesson?.id)?.lesson_id || target.lists[0]?.lesson_id || '';
            synchronizeMistakes(readMistakeRows(notebook, target.book));
            renderMistakes();
        } catch (error) {
            if (currentDirectAdd(target)) { target.status = error.message || '暂时无法读取词表，请关闭后重试。'; target.error = true; }
        } finally {
            if (currentDirectAdd(target)) { target.loading = false; renderDirectAdd(); renderControls(); }
        }
    }
    async function submitDirectAdd() {
        const target = directAdd;
        if (!currentDirectAdd(target) || target.loading || target.saving || loading || saving || mistakeLoading || mistakeDeleting) return;
        const saved = target.lists.find((item) => item.lesson_id === target.lessonId), existing = directAddExisting(target);
        const words = (saved?.words || []).filter((word) => target.selected.has(word.text) && !existing.has(word.text));
        if (!words.length) return;
        target.saving = true; target.status = '正在加入错题本…'; target.error = false; renderControls();
        let acknowledged = false;
        try {
            const result = await backgroundRequest('/mistakes', { method: 'POST', body: { preserve_existing: true,
                items: [{ book_id: target.book, lesson_id: target.lessonId, words: cloneWords(words) }] } });
            if (!currentDirectAdd(target)) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count) || result.added_count < 0 || result.existing_count < 0
                    || result.added_count + result.existing_count !== words.length) throw new Error('保存结果未确认，选择已保留，请重试。');
            acknowledged = true;
            const notebook = await backgroundRequest(`/mistakes?book_id=${encodeURIComponent(target.book)}`);
            if (!currentDirectAdd(target)) return;
            synchronizeMistakes(readMistakeRows(notebook, target.book));
            target.selected.clear(); target.status = `已加入 ${result.added_count} 个词语，已有 ${result.existing_count} 个；原词表和已有读音保持不变。`;
            renderMistakes();
        } catch (error) {
            if (currentDirectAdd(target)) { target.error = true; target.status = acknowledged
                ? '词语已加入，但错题本暂未刷新。选择仍保留，可以重试。'
                : `${error.message || '暂时未能加入错题本。'} 选择已保留，请重试。`; }
        } finally {
            if (currentDirectAdd(target)) { target.saving = false; renderDirectAdd(); renderControls(); }
        }
    }
    function renderMistakes() {
        const container = el('dictation-mistakes-groups');
        if (pronunciationEdit?.kind === 'mistake' && (!editCurrent(pronunciationEdit) || !mistakeItems.some((item) => item.lesson_id === pronunciationEdit.lessonId
                && item.words.some((word) => word.text === pronunciationEdit.text)))) pronunciationEdit = null;
        for (const details of container.querySelectorAll('details')) {
            if (details.open) mistakeExpanded.add(details.dataset.lesson); else mistakeExpanded.delete(details.dataset.lesson);
        }
        container.replaceChildren();
        const total = mistakeItems.reduce((sum, item) => sum + item.words.length, 0);
        el('dictation-mistakes-count').textContent = mistakeLoaded ? `(${total})` : '';
        el('dictation-mistakes-empty').hidden = !mistakeLoaded || mistakeLoading || !!total;
        for (const item of mistakeItems) {
            const details = node('details', '', 'dictation-mistake-group');
            const key = `${item.book_id}:${item.lesson_id}`;
            details.dataset.lesson = key;
            details.open = mistakeExpanded.has(key);
            const summary = node('summary');
            const label = node('label', '', 'dictation-mistake-lesson');
            const checkbox = node('input'); checkbox.type = 'checkbox'; checkbox.value = item.lesson_id;
            checkbox.checked = mistakeSelections.has(item.lesson_id);
            checkbox.setAttribute('aria-label', `选择${sourceName(item.lesson)}的错词加入本轮`);
            checkbox.addEventListener('click', (event) => { event.stopPropagation(); });
            checkbox.addEventListener('change', () => {
                if (mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !current(capture())) return;
                if (checkbox.checked) mistakeSelections.add(item.lesson_id); else mistakeSelections.delete(item.lesson_id);
                renderMistakeControls();
            });
            label.append(checkbox, node('span', sourceName(item.lesson)));
            summary.append(label, node('small', `${item.words.length} 词`));
            details.appendChild(summary);
            const chips = node('div', '', 'dictation-mistake-words');
            for (const word of item.words) {
                const chip = node('div', '', 'dictation-word-chip');
                const text = node('span', word.text);
                if (word.spoken_text && word.spoken_text !== word.text) text.appendChild(node('small', readingLabel(word)));
                const remove = node('button', '×', 'dictation-remove-mistake');
                remove.type = 'button';
                remove.setAttribute('aria-label', `从${sourceName(item.lesson)}移除 ${word.text}`);
                remove.setAttribute('title', `从错题本移除“${word.text}”`);
                remove.addEventListener('click', () => removeMistake(item, word));
                chip.append(text, pronunciationButton(word, 'mistake', item), remove);
                const form = pronunciationForm(word, 'mistake', item);
                if (form) { chip.classList.add('dictation-word-chip-editing'); chip.appendChild(form); }
                chips.appendChild(chip);
            }
            details.appendChild(chips); container.appendChild(details);
        }
        setMistakeStatus(mistakeStatus, mistakeStatusError);
        renderMistakeControls();
    }
    async function loadMistakes() {
        if (!bookId || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !current(capture())) return;
        const ctx = capture(), requestedBook = bookId, sequence = ++mistakeSequence;
        mistakeLoading = true;
        setMistakeStatus('正在读取错题本…'); renderMistakeControls(); renderControls();
        try {
            const result = await request(`/mistakes?book_id=${encodeURIComponent(requestedBook)}`);
            if (!current(ctx) || requestedBook !== bookId || sequence !== mistakeSequence) return;
            synchronizeMistakes(readMistakeRows(result, requestedBook));
            if (directAdd.open) renderDirectAdd();
            setMistakeStatus(mistakeItems.length ? `共 ${mistakeItems.length} 篇课文，${mistakeItems.reduce((sum, item) => sum + item.words.length, 0)} 条错词。展开课文可查看或移除词语。` : '');
        } catch (error) {
            if (current(ctx) && requestedBook === bookId && sequence === mistakeSequence) {
                mistakeLoaded = false;
                setMistakeStatus(error.message || '暂时无法读取错题本，请点击刷新重试。', true);
            }
        } finally {
            if (current(ctx) && requestedBook === bookId && sequence === mistakeSequence) {
                mistakeLoading = false; renderMistakes(); renderControls();
            }
        }
    }
    async function setMode(mode) {
        if (loading || saving || directAdd.loading || directAdd.saving || !current(capture())) return;
        if (mode !== homeMode) resetDirectAdd();
        preserveDraft(); stopSpeech(); homeMode = mode; renderMode(); renderWords();
        if (mode === 'mistakes') await loadMistakes();
    }
    async function removeMistake(item, word) {
        if (loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !active || !current(capture()) || item.book_id !== bookId) return;
        const ctx = capture(), requestedBook = item.book_id;
        mistakeDeleting = true;
        setMistakeStatus(`正在从${sourceName(item.lesson)}移除“${word.text}”…`); renderControls();
        try {
            const result = await request(`/mistakes/${encodeURIComponent(item.book_id)}/${encodeURIComponent(item.lesson_id)}`, {
                method: 'DELETE', body: { words: [word.text] },
            });
            if (!current(ctx) || requestedBook !== bookId) return;
            if (!Number.isInteger(result.removed_count) || result.removed_count < 0) throw new Error('移除结果未确认，请再次点击该词的 × 重试。');
            mistakeItems = mistakeItems.map((group) => group.lesson_id === item.lesson_id
                ? { ...group, words: group.words.filter((entry) => entry.text !== word.text) } : group).filter((group) => group.words.length);
            if (!mistakeItems.some((group) => group.lesson_id === item.lesson_id)) mistakeSelections.delete(item.lesson_id);
            if (run) for (const entry of run.words) for (const source of entry.sources || []) {
                if (source.book_id === item.book_id && source.lesson_id === item.lesson_id && entry.text === word.text) run.savedMistakes.delete(sourceKey(source, entry));
            }
            setMistakeStatus(`已从${sourceName(item.lesson)}移除“${word.text}”。原课文词表仍可继续默写。`);
        } catch (error) { if (current(ctx) && requestedBook === bookId) setMistakeStatus(`${error.message || '暂时未能移除。'} 请再点该词旁的 × 重试。`, true); }
        finally { if (current(ctx) && requestedBook === bookId) { mistakeDeleting = false; renderMistakes(); if (directAdd.open) renderDirectAdd(); renderControls(); } }
    }
    function playbackSettings() {
        return { repetitions: Number(el('dictation-repetitions').value) === 1 ? 1 : 2,
            shuffled: el('dictation-shuffle').checked, voiceURI: el('dictation-voice').value,
            voiceSnapshot: selectedVoice(el('dictation-voice').value) };
    }
    function startMistakes() {
        if (loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !mistakeLoaded || !active || !current(capture())) return;
        const words = mistakeRunWords();
        if (!words.length) { setMistakeStatus('先勾选至少一篇有错词的课文，再开始复习。', true); return; }
        makeRun(words, { ...playbackSettings(), title: '错题本复习', kind: 'mistakes', book_id: bookId, lesson_id: null,
            number: null, lessonCount: mistakeItems.filter((item) => mistakeSelections.has(item.lesson_id)).length });
    }
    async function loadBook(nextBook) {
        preserveDraft();
        stopSpeech();
        resetDirectAdd();
        bookId = nextBook;
        pronunciationEdit = null;
        lesson = null;
        wordlist = null;
        raw = '';
        conflict = null;
        lessons = [];
        summaries = new Map();
        mistakeSequence += 1; mistakeItems = []; mistakeSelections = new Set();
        mistakeLoaded = false; mistakeLoading = false; mistakeDeleting = false; mistakeStatus = ''; mistakeStatusError = false;
        loading = true;
        el('dictation-book').value = bookId;
        const book = books.find((item) => item.id === bookId);
        el('dictation-edition').textContent = book ? [book.edition, book.catalog_note || book.source_note || book.description || ''].filter(Boolean).join(' · ') : '';
        renderDirectory(); renderEditor(); renderMistakes(); renderMode();
        const ctx = capture(true), sequence = ++requestSequence;
        try {
            const [directory, lists] = await Promise.all([
                request(`/lessons?book_id=${encodeURIComponent(bookId)}`),
                request(`/wordlists?book_id=${encodeURIComponent(bookId)}`),
            ]);
            if (!current(ctx) || sequence !== requestSequence) return;
            lessons = Array.isArray(directory.items) ? directory.items : [];
            summaries = new Map((lists.items || []).map((item) => [item.lesson_id, item]));
            message(lessons.length ? '' : '这本课本暂时没有目录，可以添加自己的课文。');
        } catch (error) {
            if (current(ctx) && sequence === requestSequence) {
                loaded = false;
                message(error.message || '课文目录暂时未能读取，请重新打开生词默写。', true);
            }
        } finally {
            if (current(ctx) && sequence === requestSequence) { loading = false; renderDirectory(); renderControls(); }
        }
        if (current(ctx) && sequence === requestSequence && homeMode === 'mistakes') await loadMistakes();
    }
    async function selectLesson(item) {
        if (loading || saving || directAdd.loading || directAdd.saving || !signedIn() || !item) return;
        preserveDraft(); stopSpeech();
        lesson = item;
        if (pronunciationEdit?.kind === 'wordlist') pronunciationEdit = null;
        wordlist = null; raw = ''; conflict = null;
        loading = true;
        message(); stateLabel('正在读取…'); renderEditor(); renderDirectory();
        const ctx = capture(true), sequence = ++lessonSequence;
        try {
            const data = await request(`/wordlists/${encodeURIComponent(bookId)}/${encodeURIComponent(item.id)}`);
            if (!current(ctx) || sequence !== lessonSequence) return;
            if (!data.wordlist || !Array.isArray(data.wordlist.words) || !Number.isSafeInteger(data.wordlist.revision)) throw new Error('词表读取结果不完整，请重试。');
            wordlist = data.wordlist;
            raw = formatWords(wordlist.words);
            summaries.set(item.id, wordlist);
            stateLabel(wordlist.revision ? '已保存' : '还没有词语');
            restoreDraft();
        } catch (error) {
            if (current(ctx) && sequence === lessonSequence) message(error.message || '词表暂时未能读取，请重新选择课文。', true);
        } finally {
            if (current(ctx) && sequence === lessonSequence) {
                loading = false; renderEditor(); renderDirectory();
                if (wordlist && active && !el('dictation-home').hidden && homeMode === 'lessons') {
                    el('dictation-switch').setAttribute('aria-expanded', 'false');
                    const title = el('dictation-lesson-title');
                    title.focus({ preventScroll: true });
                    title.scrollIntoView?.({ block: 'nearest' });
                }
            }
        }
    }
    async function save() {
        if (!wordlist || loading || saving || directAdd.loading || directAdd.saving || conflict || !signedIn()) return false;
        let parsed;
        try { parsed = parseWords(raw); }
        catch (error) { preserveDraft(); message(error.message, true); return false; }
        if (unchanged(parsed.words)) {
            removeBackup(); stateLabel(wordlist.revision ? '已保存' : '还没有词语'); prepareAudio(parsed.words); return true;
        }
        preserveDraft();
        const ctx = capture(true), sentRaw = raw, sentWords = cloneWords(parsed.words);
        saving = true; stateLabel('正在保存…'); renderControls();
        try {
            const result = await request(`/wordlists/${encodeURIComponent(bookId)}/${encodeURIComponent(lesson.id)}`, {
                method: 'PUT', body: { base_revision: wordlist.revision, words: sentWords },
            });
            if (!current(ctx)) return false;
            if (!result.wordlist || !Number.isSafeInteger(result.wordlist.revision) || !Array.isArray(result.wordlist.words)) throw new Error('保存结果未确认，请重试保存。');
            wordlist = result.wordlist;
            summaries.set(lesson.id, wordlist);
            // Controls are frozen while saving, but retain any unexpected new input defensively.
            if (raw === sentRaw) { raw = formatWords(wordlist.words); removeBackup(); }
            else preserveDraft();
            stateLabel(raw === formatWords(wordlist.words) ? '已保存' : '本机有修改，待保存');
            message(parsed.duplicates ? `词表已保存，重复词语已合并，共 ${wordlist.words.length} 个。` : '词表已保存。');
            prepareAudio(wordlist.words);
            return true;
        } catch (error) {
            if (!current(ctx)) return false;
            if (error.status === 409) {
                conflict = { localRaw: raw, baseRevision: wordlist.revision, cloud: null };
                stateLabel('本机内容已保留，等待对照');
                message('另一页面已经更新这课词表。你的输入已留在本机，请先复制并对照云端词表。', true);
            } else {
                stateLabel('本机待保存');
                message(error.message || '暂时未能保存，请保留本页并重试。', true);
            }
            preserveDraft();
            return false;
        } finally {
            if (current(ctx)) { saving = false; renderEditor(); renderDirectory(); }
        }
    }
    async function inspectCloud() {
        if (!conflict || loading || saving) return null;
        const ctx = capture(true), original = conflict;
        loading = true; renderControls();
        try {
            const result = await request(`/wordlists/${encodeURIComponent(bookId)}/${encodeURIComponent(lesson.id)}`);
            if (!current(ctx) || conflict !== original) return null;
            if (!result.wordlist || !Array.isArray(result.wordlist.words) || !Number.isSafeInteger(result.wordlist.revision)) throw new Error('云端词表暂未读取完整，请重试。');
            conflict.cloud = result.wordlist;
            el('dictation-cloud-preview').textContent = formatWords(result.wordlist.words) || '（云端词表为空）';
            el('dictation-cloud-preview').hidden = false;
            return result.wordlist;
        } catch (error) { if (current(ctx)) message(error.message || '暂时无法读取云端词表，本机内容仍保留着。', true); return null; }
        finally { if (current(ctx)) { loading = false; renderControls(); } }
    }
    async function copyLocal() {
        if (!conflict) return;
        const original = conflict.localRaw, ctx = capture(true);
        try {
            await navigator.clipboard.writeText(original);
            if (current(ctx)) message('本机词表已复制，可以粘贴到笔记中保留。');
        } catch (_) {
            if (!current(ctx)) return;
            const preview = el('dictation-cloud-preview');
            preview.textContent = original;
            preview.hidden = false;
            message('浏览器未允许自动复制。本机词表已显示在下方，请选中文字复制。', true);
        }
    }
    async function acceptCloud() {
        if (!conflict || loading || saving) return;
        const ctx = capture(true), original = conflict;
        // Re-read immediately before accepting so the editor receives the latest revision.
        const latest = await inspectCloud();
        if (!latest || !current(ctx) || conflict !== original) return;
        wordlist = latest;
        if (pronunciationEdit?.kind === 'wordlist') { pronunciationDrafts.delete(editKey(pronunciationEdit)); pronunciationEdit = null; }
        summaries.set(lesson.id, wordlist);
        raw = formatWords(wordlist.words);
        conflict = null; removeBackup();
        stateLabel('已载入云端词表'); message('已使用云端词表，可以继续编辑。');
        renderEditor(); renderDirectory();
    }
    async function addLesson() {
        if (loading || saving || directAdd.loading || directAdd.saving || !bookId || !signedIn()) return;
        const title = normalized(el('dictation-custom-title').value);
        const numberRaw = el('dictation-custom-number').value.trim();
        const number = numberRaw ? Number(numberRaw) : null;
        if (!title || Array.from(title).length > 80) { message('请填写 1～80 字的课文名称。', true); return; }
        if (numberRaw && (!Number.isInteger(number) || number < 1 || number > 999)) { message('课号请填写 1～999 的整数，也可以留空。', true); return; }
        preserveDraft();
        const ctx = capture(true);
        loading = true; renderControls(); message();
        let created = null;
        try {
            const result = await request('/lessons', { method: 'POST', body: { book_id: bookId, title, number } });
            if (!current(ctx)) return;
            if (!result.lesson?.id) throw new Error('课文添加结果未确认，请重试。');
            created = result.lesson;
            if (!lessons.some((item) => item.id === created.id)) lessons.push(created);
            el('dictation-custom-title').value = '';
            el('dictation-custom-number').value = '';
            expandedUnits.add(`${bookId}:我的补充课文`);
        } catch (error) { if (current(ctx)) message(error.message || '暂时未能添加课文，请重试。', true); }
        finally { if (current(ctx)) { loading = false; renderDirectory(); } }
        if (created && current(ctx)) await selectLesson(created);
    }

    function mandarinVoice(voice) {
        const lang = String(voice.lang || '').toLowerCase().replace(/_/g, '-');
        if (/^(yue|zh-(hk|mo))($|-)/u.test(lang) || /cantonese|粤语|廣東話|广东话/iu.test(voice.name || '')) return false;
        return /^cmn($|-)/u.test(lang) || /^zh($|-(cn|tw|sg|hans|hant)($|-))/u.test(lang);
    }
    function voiceRank(voice) {
        const lang = String(voice.lang || '').toLowerCase().replace(/_/g, '-');
        const region = /(^|-)cn($|-)/u.test(lang) || /^(zh|cmn)-hans$/u.test(lang) ? 10000
            : lang === 'cmn' ? 9000 : lang === 'zh' ? 8000 : /^zh-sg($|-)/u.test(lang) ? 7000 : 5000;
        const natural = /natural|enhanced|premium|高质量|增强|优质/iu.test(voice.name || '');
        const familiar = /xiaoxiao|yunxi|xiaoyi|ting[- ]?ting|晓晓|云希|晓伊|婷婷/iu.test(voice.name || '');
        return region + (natural ? 300 : 0) + (familiar ? 60 : 0) + (voice.localService ? 5 : 0) + (voice.default ? 1 : 0);
    }
    function voiceIdentity(voice) { return { voiceURI: voice.voiceURI || '', name: voice.name || '', lang: voice.lang || '' }; }
    function voiceLanguage(lang) { return String(lang || '').toLowerCase().replace(/_/g, '-'); }
    function readVoicePreference() {
        let encoded;
        try { encoded = localStorage.getItem(VOICE_KEY); }
        catch (_) { voiceStorageReady = false; return null; }
        try {
            const saved = JSON.parse(encoded || 'null');
            if (!saved || typeof saved.voiceURI !== 'string' || saved.voiceURI.length > 1000
                    || typeof saved.name !== 'string' || saved.name.length > 200 || typeof saved.lang !== 'string' || saved.lang.length > 64
                    || /[\p{Cc}\p{Cf}\p{Cs}]/u.test(saved.voiceURI + saved.name + saved.lang) || !mandarinVoice(saved)) return null;
            return saved;
        } catch (_) { return null; }
    }
    function preferredVoice() {
        if (!voicePreference) return null;
        return voices.find((voice) => voicePreference.voiceURI && voice.voiceURI === voicePreference.voiceURI)
            || voices.find((voice) => voice.name === voicePreference.name && voiceLanguage(voice.lang) === voiceLanguage(voicePreference.lang)) || null;
    }
    function detectVoices() {
        try { voices = (window.speechSynthesis?.getVoices() || []).filter(mandarinVoice).sort((a, b) => voiceRank(b) - voiceRank(a)); }
        catch (_) { voices = []; }
        const select = el('dictation-voice');
        select.replaceChildren();
        if (voices.length) {
            for (const voice of voices) {
                const option = node('option', `${voice.name}（${voice.lang}）`);
                option.value = voice.voiceURI || voice.name;
                select.appendChild(option);
            }
            const selected = preferredVoice() || voices[0];
            select.value = selected.voiceURI || selected.name;
        } else {
            const option = node('option', '暂未检测到普通话语音'); option.value = ''; select.appendChild(option); select.value = '';
        }
        select.disabled = !voices.length;
        el('dictation-voice').closest?.('details')?.classList.toggle('study-voice-unavailable', !voices.length && !audioCapabilities.kokoro);
        el('dictation-voice-status').textContent = voices.length
            ? (voicePreference && !preferredVoice() ? '已记住的声音暂未就绪，先使用其他普通话语音。'
                : audioCapabilities.kokoro ? '按正常语速朗读，所选设备普通话声音用于备用。' : '使用设备普通话语音，按正常语速朗读。')
                + (voiceStorageReady ? '选好的声音会在这台设备上记住。' : '这台设备暂时不能记住设置，本次页面仍可使用所选声音。') + '多音字可逐词修正读音。'
            : audioCapabilities.kokoro ? '按正常语速朗读。设备暂时没有普通话备用声音，若朗读失败请稍后重试。'
                : '未检测到普通话语音。请在设备的语音设置中添加普通话语音，再重新检测；也可换用支持中文朗读的浏览器。';
    }
    function selectedVoice(uri) {
        return voices.find((voice) => (voice.voiceURI || voice.name) === uri) || voices[0] || null;
    }
    function releaseAudio() {
        const audio = playerAudio; playerAudio = null;
        if (audio) { audio.onended = null; audio.onerror = null; try { audio.pause(); } catch (_) { /* Already stopped. */ } }
        if (audioUrl) { try { URL.revokeObjectURL(audioUrl); } catch (_) { /* Optional cleanup. */ } audioUrl = ''; }
    }
    function stopSpeech() {
        const interruptedPlayer = speaking && speechMode === 'player';
        speechEpoch += 1;
        clearTimeout(repeatTimer); clearTimeout(watchdog); clearTimeout(fetchTimer); clearTimeout(capabilityTimer);
        repeatTimer = null; watchdog = null; fetchTimer = null; capabilityTimer = null;
        if (capabilityFetch) { capabilityFetch.abort(); capabilityFetch = null; }
        if (audioFetch) { audioFetch.abort(); audioFetch = null; }
        if (utterance) { utterance.onend = null; utterance.onerror = null; }
        utterance = null; releaseAudio(); speaking = false; speechMode = '';
        if (interruptedPlayer && run) { run.read = false; run.status = '播放已暂停，点播放重听本词'; }
        try { window.speechSynthesis?.cancel(); } catch (_) { /* No speech queue. */ }
    }
    function clearAnswer() {
        answerSequence += 1;
        if (run) { run.answerVisible = false; run.answerBusy = false; run.answerStatus = ''; run.answerError = false; }
        el('dictation-answer').hidden = true;
        el('dictation-answer-text').textContent = '';
        el('dictation-answer-status').textContent = '';
        el('dictation-answer-show').setAttribute('aria-expanded', 'false');
    }
    function currentAnswerSaved() {
        const word = run?.words[run.index];
        return !!word?.sources?.length && word.sources.every((source) => run.savedMistakes.has(sourceKey(source, word)));
    }
    function renderAnswer() {
        const shown = !!run?.answerVisible && !run.completed && !el('dictation-player').hidden;
        el('dictation-answer').hidden = !shown;
        el('dictation-answer-show').setAttribute('aria-expanded', String(shown));
        el('dictation-answer-show').textContent = shown ? '收起当前答案' : '查看当前答案';
        el('dictation-answer-text').textContent = shown ? run.words[run.index].text : '';
        const saved = currentAnswerSaved();
        const addLabel = run?.answerBusy ? '正在加入…' : saved ? '已加入错题本' : run?.answerError ? '重试加入错题本' : '加入错题本';
        el('dictation-answer-add').disabled = !shown || run.answerBusy || saved;
        el('dictation-answer-add').textContent = addLabel;
        const flashcardAdd = el('dictation-flashcard-add');
        flashcardAdd.hidden = el('dictation-flashcard-word').hidden;
        flashcardAdd.disabled = flashcardAdd.hidden || run.answerBusy || saved;
        flashcardAdd.textContent = addLabel;
        flashcardAdd.dataset.saved = String(saved);
        const flashcardError = el('dictation-flashcard-error');
        flashcardError.hidden = flashcardAdd.hidden || !run.answerError;
        flashcardError.textContent = flashcardError.hidden ? '' : run.answerStatus;
        el('dictation-answer-skip').disabled = !!run?.answerBusy;
        el('dictation-answer-skip').textContent = saved ? '收起答案' : '暂不加入';
        el('dictation-answer-status').textContent = shown ? run.answerStatus || (saved ? '这个词已加入错题本，原有读音会保留。' : '点击“加入错题本”才会保存，查看答案不会自动加入。') : '';
        el('dictation-answer-status').classList.toggle('dictation-status-error', !!run?.answerError);
    }
    function showAnswer() {
        if (!run || run.flashcards || run.completed || run.answerBusy || !playbackVisible() || el('dictation-player').hidden || !current(capture())) return;
        if (run.answerVisible) { hideAnswer(); return; }
        stopSpeech(); run.visited.add(run.index); run.answerViewed.add(run.index);
        run.answerVisible = true;
        renderPlayer();
    }
    function hideAnswer() {
        if (!run || run.answerBusy) return;
        clearAnswer(); renderPlayer();
    }
    async function addCurrentMistake() {
        if (!run || run.completed || run.answerBusy || currentAnswerSaved() || !playbackVisible() || el('dictation-player').hidden || !current(capture())) return;
        if (!(run.flashcards ? run.flashcardRevealed : run.answerVisible)) return;
        const ctx = capture(), target = run, index = run.index, sequence = ++answerSequence;
        const word = cloneWords([run.words[index]])[0], groups = new Map();
        for (const source of word.sources || []) {
            if (target.savedMistakes.has(sourceKey(source, word))) continue;
            const key = JSON.stringify([source.book_id, source.lesson_id]);
            if (!groups.has(key)) groups.set(key, { book_id: source.book_id, lesson_id: source.lesson_id,
                words: [{ text: word.text, spoken_text: word.spoken_text || word.text }] });
        }
        const items = Array.from(groups.values());
        if (!items.length) { target.answerError = true; target.answerStatus = '本词缺少课文来源，尚未加入。请回对应课文重新开始。'; renderAnswer(); return; }
        const attached = () => current(ctx) && active && run === target && target.index === index && sequence === answerSequence
            && !target.completed && !el('dictation-player').hidden;
        target.answerBusy = true; target.answerError = false; target.answerStatus = '正在加入错题本…'; renderPlayer();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { preserve_existing: true, items } });
            if (!attached()) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count) || result.added_count < 0 || result.existing_count < 0
                    || result.added_count + result.existing_count !== items.length) throw new Error('保存结果未确认，请重试；不会重复加入。');
            for (const source of word.sources) target.savedMistakes.add(sourceKey(source, word));
            target.answerStatus = `已加入错题本：新增 ${result.added_count} 条，已有 ${result.existing_count} 条。`;
            if (items.some((item) => item.book_id === bookId)) mistakeLoaded = false;
        } catch (error) {
            if (!attached()) return;
            target.answerError = true; target.answerStatus = `${error.message || '暂时未能加入。'} 请点击“重试加入错题本”。`;
        } finally { if (attached()) { target.answerBusy = false; renderPlayer(); } }
    }
    function jumpToWord() {
        if (!run || run.completed || run.answerBusy || !playbackVisible() || el('dictation-player').hidden || !current(capture())) return;
        const value = String(el('dictation-jump-index').value).trim(), position = Number(value);
        if (!/^\d+$/u.test(value) || !Number.isSafeInteger(position) || position < 1 || position > run.words.length) {
            message(`请输入 1～${run.words.length} 之间的词语序号。`, true); return;
        }
        stopSpeech(); clearAnswer(); run.index = position - 1; run.read = false; run.flashcardRevealed = false;
        run.status = run.flashcards ? `已到第 ${run.index + 1} 张` : `已到第 ${run.index + 1} 个`; message(); renderPlayer();
        focusPracticeTitle('player');
    }
    function canContinue() {
        return run.read || (run.flashcards ? run.flashcardRevealed : run.answerViewed.has(run.index));
    }
    function renderPlayer() {
        if (!run) return;
        const { flashcards, flashcardRevealed } = run;
        const player = el('dictation-player');
        player.dataset.practice = flashcards ? 'flashcards' : 'dictation';
        el('dictation-player-title').textContent = flashcards ? '闪卡复习'
            : run.kind === 'mistakes' ? '错词复习' : run.number ? `第 ${run.number} 课 · 生词默写` : '生词默写';
        el('dictation-position').textContent = flashcards
            ? `第 ${run.index + 1} 张 / 共 ${run.words.length} 张` : `第 ${run.index + 1} 个 / 共 ${run.words.length} 个`;
        const progress = el('dictation-progress');
        progress.max = run.words.length;
        progress.value = flashcards ? run.answerViewed.size : run.heard.size;
        progress.setAttribute('aria-label', flashcards ? '闪卡复习进度' : '已完整听读的词语进度');
        const word = el('dictation-flashcard-word');
        word.hidden = !flashcardRevealed || player.hidden || run.completed;
        word.textContent = word.hidden ? '' : run.words[run.index].text;
        word.classList.toggle('study-long', word.textContent.length > 8);
        const status = el('dictation-play-status');
        status.hidden = run.answerVisible || (flashcardRevealed && run.read);
        status.textContent = run.status || (run.read ? '写好后，继续下一个' : '准备默写');
        el('dictation-player-settings').textContent = `正常语速 · 每词 ${run.repetitions} 遍${run.shuffled ? ' · 已打乱顺序' : ''}`;
        el('dictation-player-instruction').hidden = flashcards;
        player.dataset.speaking = String(speaking);
        el('dictation-player-instruction').textContent = run.answerVisible ? '按空格先收起答案，留在本词；想继续也可以点“下一个”。' : '在纸上写好后，按空格或点“下一个”。';
        el('dictation-session-count').textContent = flashcards
            ? `已复习 ${progress.value} 张` : `已听完 ${progress.value} 个`;
        el('dictation-play').textContent = speaking ? '朗读中' : run.read ? '再听一遍' : '播放本词';
        el('dictation-play').disabled = speaking || run.answerBusy;
        const nextButton = el('dictation-next'), last = run.index === run.words.length - 1;
        nextButton.disabled = speaking || run.answerBusy || !canContinue();
        nextButton.textContent = flashcards
            ? (!flashcardRevealed ? '显示词语' : last ? '完成复习' : '下一张')
            : (last ? '完成并对照' : '下一个');
        nextButton.dataset.action = flashcards && !flashcardRevealed ? 'reveal' : last ? 'finish' : 'advance';
        el('dictation-answer-show').hidden = flashcards;
        el('dictation-answer-show').disabled = !!run.answerBusy;
        el('dictation-player-exit').disabled = !!run.answerBusy;
        el('dictation-jump-index').max = run.words.length;
        if (el('dictation-jump-index').dataset.runIndex !== String(run.index)) {
            el('dictation-jump-index').value = String(run.index + 1);
            el('dictation-jump-index').dataset.runIndex = String(run.index);
        }
        el('dictation-jump-index').disabled = !!run.answerBusy;
        el('dictation-jump-go').disabled = !!run.answerBusy;
        renderAnswer();
    }
    function playbackVisible() { return active && !el('dictation-panel').hidden && !document.hidden; }
    function speakWords(word, repetitions, mode) {
        if (!playbackVisible() || !current(capture()) || (mode === 'player' && (!run || run.completed || el('dictation-player').hidden))) return;
        if (speaking && mode === 'player') return;
        stopSpeech();
        speaking = true; speechMode = mode;
        const epoch = speechEpoch, ctx = capture(), running = run;
        const text = playbackText(word);
        let completed = 0, fallbackStarted = false;
        if (mode === 'player') { run.read = false; run.status = '正在准备朗读…'; renderPlayer(); }
        else message('正在准备试听…');
        const valid = () => epoch === speechEpoch && current(ctx) && playbackVisible()
            && (mode !== 'player' || run === running && !run.completed && !el('dictation-player').hidden);
        function status(text) { if (mode === 'player' && valid()) { run.status = text; renderPlayer(); } }
        function fail(detail = '') {
            if (!valid()) return;
            stopSpeech();
            if (mode === 'player' && run === running) { run.read = false; run.status = '这次未能读完，请点播放重试'; renderPlayer(); }
            message(detail || '普通话朗读没有正常读完，当前位置已保留。请检查设备声音后点播放重试。', true);
        }
        function done() {
            if (!valid()) return;
            clearTimeout(repeatTimer); clearTimeout(watchdog); clearTimeout(fetchTimer);
            repeatTimer = null; watchdog = null; fetchTimer = null;
            if (utterance) { utterance.onend = null; utterance.onerror = null; }
            utterance = null; releaseAudio(); speaking = false; speechMode = ''; speechEpoch += 1;
            if (mode === 'player') {
                run.read = true; run.heard.add(run.index);
                run.status = run.flashcards ? '想好怎么写了吗？' : '朗读完成';
                renderPlayer();
            }
            else message('试听完成，确认后就可以开始默写。');
        }
        function readingEnded(repeat) {
            if (!valid()) return;
            clearTimeout(watchdog); watchdog = null; completed += 1;
            if (completed < repetitions) {
                status('稍后再读一遍…');
                repeatTimer = setTimeout(() => { repeatTimer = null; if (valid()) repeat(); }, 700);
            } else done();
        }
        function fallback() {
            if (!valid() || fallbackStarted) return;
            fallbackStarted = true; completed = 0;
            clearTimeout(repeatTimer); clearTimeout(watchdog); repeatTimer = null; watchdog = null; releaseAudio();
            let chosen = mode === 'player' ? run.voiceSnapshot : selectedVoice(el('dictation-voice').value);
            if (mode === 'player' && !chosen) {
                chosen = run.voiceURI ? voices.find((voice) => (voice.voiceURI || voice.name) === run.voiceURI) || null : selectedVoice(el('dictation-voice').value);
                if (chosen) { run.voiceSnapshot = chosen; run.voiceURI = chosen.voiceURI || chosen.name; }
            }
            if (!window.speechSynthesis || !window.SpeechSynthesisUtterance || !chosen) {
                fail('普通话朗读暂时不可用，设备也没有普通话备用语音。当前位置已保留，请稍后重试或添加普通话语音。'); return;
            }
            message('正在使用设备普通话语音，按正常语速朗读。');
            function speakOne() {
                if (!valid()) return;
                const spoken = new window.SpeechSynthesisUtterance(text); utterance = spoken;
                spoken.voice = chosen; spoken.lang = 'zh-CN'; spoken.rate = 1; spoken.pitch = 1; spoken.volume = 1;
                spoken.onend = () => {
                    if (!valid() || utterance !== spoken) return;
                    spoken.onend = null; spoken.onerror = null; utterance = null; readingEnded(speakOne);
                };
                spoken.onerror = () => { if (valid() && utterance === spoken) fail(); };
                watchdog = setTimeout(() => { if (utterance === spoken) fail(); }, 45000);
                status('正在朗读，请听清…');
                try { window.speechSynthesis.resume?.(); window.speechSynthesis.speak(spoken); } catch (_) { fail(); }
            }
            speakOne();
        }
        function playBlob(blob) {
            if (!valid()) return;
            if (!window.Audio || !URL.createObjectURL) { fallback(); return; }
            let audio, audioPass = 0;
            try {
                audioUrl = URL.createObjectURL(blob); audio = new window.Audio(); playerAudio = audio;
                audio.src = audioUrl; audio.preload = 'auto'; audio.playbackRate = 1; audio.defaultPlaybackRate = 1;
            } catch (_) { fallback(); return; }
            function playOne() {
                if (!valid() || playerAudio !== audio) return;
                const pass = ++audioPass;
                try {
                    audio.currentTime = 0;
                    audio.onended = () => {
                        if (!valid() || playerAudio !== audio || audioPass !== pass) return;
                        audioPass += 1; audio.onended = null; audio.onerror = null; readingEnded(playOne);
                    };
                    audio.onerror = () => { if (valid() && playerAudio === audio && audioPass === pass) fallback(); };
                    watchdog = setTimeout(() => { if (playerAudio === audio && audioPass === pass) fallback(); }, 45000);
                    status('正在朗读，请听清…');
                    const playing = audio.play();
                    if (playing?.catch) playing.catch(() => { if (valid() && playerAudio === audio) fallback(); });
                } catch (_) { fallback(); }
            }
            playOne();
        }
        async function fetchAudio() {
            const controller = new AbortController(); audioFetch = controller;
            fetchTimer = setTimeout(() => { controller.abort(); if (valid() && audioFetch === controller) fallback(); }, 25000);
            try {
                const response = await fetch('/api/subjects/chinese/dictation/audio', {
                    method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'audio/wav', Authorization: `Bearer ${ctx.token}` },
                    body: JSON.stringify({ text }), signal: controller.signal, credentials: 'same-origin', cache: 'no-store',
                });
                if (!valid() || fallbackStarted) return;
                if (response.status === 401 || response.status === 403) { fail('登录状态已失效，请重新登录后继续默写。'); return; }
                if (!response.ok) throw new Error('Audio unavailable');
                const type = response.headers?.get?.('Content-Type') || '';
                if (type && !/^audio\/(wav|x-wav|wave|vnd\.wave)(;|$)/iu.test(type)) throw new Error('Invalid audio response');
                const blob = await response.blob();
                if (!valid() || fallbackStarted) return;
                if (!blob || !blob.size) throw new Error('Empty audio');
                clearTimeout(fetchTimer); fetchTimer = null;
                if (audioFetch === controller) audioFetch = null;
                playBlob(blob);
            } catch (_) { if (valid()) fallback(); }
            finally {
                if (epoch === speechEpoch) { clearTimeout(fetchTimer); fetchTimer = null; }
                if (audioFetch === controller) audioFetch = null;
            }
        }
        async function chooseCurrentVoiceRoute() {
            const controller = new AbortController(); capabilityFetch = controller;
            let finished = false;
            const sequence = ++capabilitiesSequence;
            capabilityTimer = setTimeout(() => {
                if (finished || !valid()) return;
                finished = true; controller.abort();
                if (capabilityFetch === controller) capabilityFetch = null;
                capabilityTimer = null; fallback();
            }, 1500);
            try {
                const response = await fetch('/api/subjects/chinese/dictation/audio/capabilities', {
                    headers: { Accept: 'application/json', Authorization: `Bearer ${ctx.token}` },
                    signal: controller.signal, credentials: 'same-origin', cache: 'no-store',
                });
                if (!valid() || finished) return;
                if (response.status === 401 || response.status === 403) { finished = true; fail('登录状态已失效，请重新登录后继续默写。'); return; }
                if (!response.ok) throw new Error('Voice capability unavailable');
                const result = await response.json();
                if (!valid() || finished) return;
                finished = true; clearTimeout(capabilityTimer); capabilityTimer = null;
                if (capabilityFetch === controller) capabilityFetch = null;
                const caps = { kokoro: result?.kokoro === true, prepare: result?.prepare === true };
                if (sequence === capabilitiesSequence) { audioCapabilities = caps; detectVoices(); }
                if (caps.kokoro) void fetchAudio(); else fallback();
            } catch (_) { if (valid() && !finished) { finished = true; fallback(); } }
            finally {
                if (capabilityFetch === controller) { clearTimeout(capabilityTimer); capabilityTimer = null; capabilityFetch = null; }
            }
        }
        void chooseCurrentVoiceRoute();
    }
    function makeRun(words, settings) {
        stopSpeech(); clearAnswer();
        let snapshot = cloneWords(words);
        if (settings.shuffled) {
            for (let i = snapshot.length - 1; i > 0; i -= 1) {
                const j = Math.floor(Math.random() * (i + 1));
                [snapshot[i], snapshot[j]] = [snapshot[j], snapshot[i]];
            }
        }
        run = { ...settings, flashcards: !!settings.flashcards, flashcardRevealed: false,
            voiceSnapshot: settings.voiceSnapshot || (settings.voiceURI ? voices.find((voice) => (voice.voiceURI || voice.name) === settings.voiceURI) : null),
            words: snapshot, index: 0, read: false, heard: new Set(), visited: new Set(), answerViewed: new Set(), checked: new Set(),
            answerVisible: false, answerBusy: false, answerStatus: '', answerError: false,
            savedMistakes: new Set(settings.savedMistakes || []), mistakeSaveBusy: false, saveError: false, saveMessage: '',
            completed: false, status: '准备默写' };
        el('dictation-jump-index').value = '1'; el('dictation-jump-index').dataset.runIndex = '0';
        prepareAudio(snapshot);
        message(); showView('player'); renderPlayer();
        focusPracticeTitle('player');
        if (run.flashcards) playCurrent();
    }
    async function startPractice({ saveFirst = false, flashcards = false } = {}) {
        if (loading || saving || directAdd.loading || directAdd.saving || !wordlist || conflict || !active || !current(capture(true))) return;
        const ctx = capture(true), startingView = viewSequence;
        let words;
        try { words = selectedPracticeWords(parseWords(raw).words); }
        catch (error) { message(error.message, true); return; }
        if (!words.length) { message('先勾选至少一个词语，再开始默写。', true); return; }
        const selectedTexts = new Set(words.map((word) => word.text));
        if (saveFirst) {
            if (!await save() || !current(ctx) || !active || viewSequence !== startingView || el('dictation-home').hidden || !playbackVisible()) return;
            words = wordlist.words.filter((word) => selectedTexts.has(word.text));
        } else {
            preserveDraft();
            if (!current(ctx)) return;
        }
        const source = { book_id: bookId, lesson_id: lesson.id, title: lesson.title, number: lesson.number };
        words = cloneWords(words).map((word) => ({ ...word, sources: cloneSources([source]) }));
        if (!words.length) { message('先录入至少一个词语，再开始默写。', true); return; }
        makeRun(words, { ...playbackSettings(), flashcards, number: lesson.number, title: lesson.title, kind: 'lesson',
            book_id: source.book_id, lesson_id: source.lesson_id });
    }
    function start() { return startPractice({ saveFirst: true }); }
    function playCurrent() {
        if (!run || run.completed || speaking || run.answerBusy || !playbackVisible() || el('dictation-player').hidden || !current(capture())) return;
        if (run.flashcards) message();
        clearAnswer(); run.visited.add(run.index);
        speakWords(run.words[run.index], run.repetitions, 'player');
    }
    function next() {
        if (!run || run.completed || speaking || run.answerBusy || !canContinue()
                || !playbackVisible() || el('dictation-player').hidden || !current(capture())) return;
        if (run.flashcards && !run.flashcardRevealed) {
            run.flashcardRevealed = true;
            run.answerViewed.add(run.index);
            renderPlayer();
            return;
        }
        if (run.index === run.words.length - 1) { finish(false); return; }
        clearAnswer();
        run.index += 1; run.read = false; run.flashcardRevealed = false; run.status = '正在准备下一词…';
        renderPlayer(); playCurrent();
    }
    function finish(early) {
        if (!run || run.answerBusy || !current(capture())) return;
        stopSpeech(); run.completed = true; run.early = !!early;
        renderFinish(); message(); showView('finish');
        focusPracticeTitle('finish');
    }
    function selectedReviewWords() {
        return run ? run.words.filter((_, index) => run.checked.has(index) && run.heard.has(index)) : [];
    }
    function pendingMistakeGroups() {
        const groups = new Map();
        for (const word of selectedReviewWords()) for (const source of word.sources || []) {
            if (run.savedMistakes.has(sourceKey(source, word))) continue;
            const key = JSON.stringify([source.book_id, source.lesson_id]);
            if (!groups.has(key)) groups.set(key, { book_id: source.book_id, lesson_id: source.lesson_id, words: new Map() });
            groups.get(key).words.set(word.text, { text: word.text, spoken_text: word.spoken_text || word.text });
        }
        return Array.from(groups.values()).map((group) => ({ ...group, words: Array.from(group.words.values()) }));
    }
    function renderFinishControls() {
        if (!run) return;
        const selected = selectedReviewWords(), pending = pendingMistakeGroups();
        const busy = run.mistakeSaveBusy;
        el('dictation-save-mistakes').disabled = busy || !selected.length || !pending.length;
        el('dictation-save-mistakes').textContent = busy ? '正在加入…' : selected.length && !pending.length ? '已加入错题本'
            : run.saveError ? '重试加入错题本' : '加入错题本';
        el('dictation-mistakes-save-state').textContent = run.saveMessage || (!selected.length ? '尚未选择错词'
            : pending.length ? `已勾选 ${selected.length} 个词语，点击“加入错题本”才会保存。` : `所选 ${selected.length} 个词语已加入错题本。`);
        el('dictation-mistakes-save-state').classList.toggle('dictation-status-error', run.saveError);
        el('dictation-retry-selected').disabled = busy || !selected.length;
        el('dictation-retry-all').disabled = busy;
        el('dictation-finish-back').disabled = busy;
        for (const input of el('dictation-review-list').querySelectorAll('input')) input.disabled = busy || !run.heard.has(Number(input.value));
    }
    function renderFinish() {
        if (!run) return;
        const list = el('dictation-review-list'); list.replaceChildren();
        const { flashcards } = run;
        el('dictation-finish').dataset.practice = flashcards ? 'flashcards' : 'dictation';
        el('dictation-finish-title').textContent = flashcards ? (run.early ? '闪卡复习已结束' : '闪卡复习完成') : '本轮对照';
        for (const id of ['finish-eyebrow', 'finish-instruction', 'review-list', 'finish-mistakes', 'retry-selected']) {
            el(`dictation-${id}`).hidden = flashcards;
        }
        if (flashcards) {
            el('dictation-finish-label').textContent = `${run.title} · 已复习 ${run.answerViewed.size} / ${run.words.length} 个词语`;
            renderFinishControls();
            return;
        }
        el('dictation-finish-label').textContent = `${run.title}${run.kind === 'mistakes' ? ` · ${run.lessonCount} 篇课文` : ''} · 已完整听读 ${run.heard.size} / ${run.words.length} 个词语${run.early ? '，本轮已提前结束' : ''}${run.heard.size < run.words.length ? '；未练或未听完的词仅供对照，不能标错' : ''}。`;
        for (const [index, word] of run.words.entries()) {
            const label = node('label', '', 'dictation-review-word');
            const checkbox = node('input'); checkbox.type = 'checkbox'; checkbox.value = String(index);
            checkbox.checked = run.checked.has(index);
            checkbox.setAttribute('aria-label', `将“${word.text}”标为本次错词`);
            const heard = run.heard.has(index);
            checkbox.disabled = !heard || run.mistakeSaveBusy;
            label.classList.toggle('dictation-word-unheard', !heard);
            checkbox.addEventListener('change', () => {
                if (!run || run.mistakeSaveBusy || !run.heard.has(index) || !current(capture())) return;
                if (checkbox.checked) run.checked.add(index); else run.checked.delete(index);
                run.saveMessage = ''; run.saveError = false; renderFinishControls();
            });
            const text = node('span', word.text);
            text.appendChild(node('small', (word.sources || []).map(sourceName).join('、'), 'dictation-review-origin'));
            if (!heard) text.appendChild(node('small', !run.visited.has(index) ? '未练／已跳过，不能标错'
                : run.answerViewed.has(index) ? '已查看答案，未听完，不能标错' : '未听完，不能标错', 'dictation-review-origin'));
            label.append(checkbox, text); list.appendChild(label);
        }
        renderFinishControls();
    }
    async function saveMistakes() {
        if (!run?.completed || run.mistakeSaveBusy || !active || !current(capture())) return;
        const selected = selectedReviewWords(), items = pendingMistakeGroups();
        if (!selected.length || !items.length) return;
        const total = items.reduce((sum, item) => sum + item.words.length, 0);
        if (total > 2000 || items.length > 100 || items.some((item) => item.words.length > 1000)) {
            run.saveError = true; run.saveMessage = '一次最多保存 2000 条课文错词、100 篇课文，每课最多 1000 条。勾选已保留，请减少本次选择后分批保存。'; renderFinishControls(); return;
        }
        if (selected.some((word) => !word.sources?.length)) {
            run.saveError = true; run.saveMessage = '部分词语缺少课文来源，尚未保存。请返回对应课文重新默写。'; renderFinishControls(); return;
        }
        const ctx = capture(), target = run;
        const sentKeys = selected.flatMap((word) => (word.sources || []).map((source) => sourceKey(source, word)));
        run.mistakeSaveBusy = true; run.saveError = false; run.saveMessage = '正在保存错词，请稍候…'; renderFinishControls();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { items } });
            if (!current(ctx) || run !== target) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count)
                    || result.added_count < 0 || result.existing_count < 0 || result.added_count + result.existing_count !== total) throw new Error('保存结果未确认，请重试。重复提交不会重复收录。');
            sentKeys.forEach((key) => target.savedMistakes.add(key));
            target.saveMessage = `已加入错题本：新增 ${result.added_count} 条，已有 ${result.existing_count} 条。`;
            target.saveError = false;
            if (items.some((item) => item.book_id === bookId)) mistakeLoaded = false;
        } catch (error) {
            if (!current(ctx) || run !== target) return;
            target.saveError = true; target.saveMessage = `${error.message || '暂时未能保存。'} 勾选已保留，请点击“重试加入错题本”。`;
        } finally { if (current(ctx) && run === target) { target.mistakeSaveBusy = false; renderFinishControls(); } }
    }
    function retry(all) {
        if (!run?.completed || run.mistakeSaveBusy || !active || !current(capture())) return;
        const words = all ? run.words : selectedReviewWords();
        if (!words.length) return;
        makeRun(words, { flashcards: run.flashcards, number: run.number, title: run.title, repetitions: run.repetitions, shuffled: run.shuffled, voiceURI: run.voiceURI,
            voiceSnapshot: run.voiceSnapshot, kind: run.kind, book_id: run.book_id, lesson_id: run.lesson_id, lessonCount: run.lessonCount, savedMistakes: run.savedMistakes });
    }
    function backHome() { stopSpeech(); showView('home'); renderControls(); }
    function leaveView() { preserveDraft(); active = false; resetDirectAdd(); stopSpeech(); cancelBackgroundRequests(); showView('home'); }
    function reset() {
        preserveDraft(); active = false; stopSpeech(); cancelBackgroundRequests();
        audioCapabilities = { kokoro: false, prepare: false }; capabilitiesPromise = null; capabilitiesSequence += 1;
        prepareSnapshot = []; prepareInFlight = ''; lastPrepared = ''; lastPreparedAt = 0;
        generation += 1; requestSequence += 1; lessonSequence += 1;
        boundStudent = ''; boundToken = ''; loaded = false; loading = false; saving = false;
        resetDirectAdd();
        books = []; lessons = []; summaries = new Map(); expandedUnits = new Set();
        bookId = ''; lesson = null; wordlist = null; raw = ''; conflict = null; run = null; practiceSelections = new Map();
        pronunciationEdit = null; pronunciationDrafts = new Map();
        mistakeSequence += 1; homeMode = 'lessons'; mistakeItems = []; mistakeSelections = new Set(); mistakeExpanded = new Set();
        mistakeLoading = false; mistakeLoaded = false; mistakeDeleting = false; mistakeStatus = ''; mistakeStatusError = false;
        el('dictation-book').replaceChildren(); el('dictation-lessons').replaceChildren();
        el('dictation-edition').textContent = ''; el('dictation-review-list').replaceChildren();
        el('dictation-custom-title').value = ''; el('dictation-custom-number').value = '';
        el('dictation-finish-label').textContent = ''; el('dictation-player-title').textContent = '';
        el('dictation-mistakes-save-state').textContent = '尚未选择错词';
        el('dictation-mistakes-save-state').classList.remove('dictation-status-error');
        el('dictation-save-mistakes').textContent = '加入错题本'; el('dictation-save-mistakes').disabled = true;
        el('dictation-repetitions').value = '2'; el('dictation-shuffle').checked = false;
        suppressSpaceUp = false; message(); stateLabel(''); showView('home'); renderMode(); renderMistakes(); renderEditor();
    }
    async function open() {
        if (!signedIn()) { reset(); return; }
        if (boundStudent !== learner() || boundToken !== session().token) {
            reset(); boundStudent = learner(); boundToken = session().token;
        }
        stopSpeech(); active = true; showView('home'); renderMode(); detectVoices();
        checkAudioCapabilities();
        if (loaded || loading) { if (loaded && homeMode === 'mistakes') await loadMistakes(); return; }
        const ctx = capture(), sequence = ++requestSequence;
        loading = true; renderControls();
        try {
            const result = await request('/books');
            if (!current(ctx) || sequence !== requestSequence) return;
            books = Array.isArray(result.items) ? result.items : [];
            el('dictation-book').replaceChildren();
            for (const book of books) {
                const option = node('option', book.title); option.value = book.id; el('dictation-book').appendChild(option);
            }
            loaded = true; loading = false;
            if (books.length) await loadBook(books[0].id);
            else message('课本目录暂未准备好，请稍后再来。');
        } catch (error) { if (current(ctx)) message(error.message || '课本暂未能读取，请重新打开生词默写。', true); }
        finally { if (current(ctx)) { loading = false; renderControls(); } }
    }

    el('dictation-book').addEventListener('change', () => { if (!loading && !saving && !mistakeLoading && !mistakeDeleting && !directAdd.loading && !directAdd.saving) return loadBook(el('dictation-book').value); });
    el('dictation-mode-lessons').addEventListener('click', () => setMode('lessons'));
    el('dictation-mode-mistakes').addEventListener('click', () => setMode('mistakes'));
    el('dictation-mistakes-refresh').addEventListener('click', loadMistakes);
    el('dictation-mistakes-add').addEventListener('click', openDirectAdd);
    el('dictation-mistakes-add-close').addEventListener('click', () => { if (!directAdd.loading && !directAdd.saving) { resetDirectAdd(); renderControls(); } });
    el('dictation-mistakes-add-lesson').addEventListener('change', () => {
        if (!currentDirectAdd(directAdd) || directAdd.loading || directAdd.saving) return;
        const id = el('dictation-mistakes-add-lesson').value;
        if (!directAdd.lists.some((item) => item.lesson_id === id)) return;
        directAdd.lessonId = id; directAdd.selected.clear(); directAdd.status = ''; directAdd.error = false; renderDirectAdd();
    });
    el('dictation-mistakes-add-select-all').addEventListener('click', () => {
        if (!currentDirectAdd(directAdd) || directAdd.loading || directAdd.saving || loading || saving) return;
        const saved = directAdd.lists.find((item) => item.lesson_id === directAdd.lessonId), existing = directAddExisting(directAdd);
        directAdd.selected = new Set((saved?.words || []).filter((word) => !existing.has(word.text)).map((word) => word.text));
        directAdd.status = ''; directAdd.error = false; renderDirectAdd();
    });
    el('dictation-mistakes-add-clear').addEventListener('click', () => {
        if (!currentDirectAdd(directAdd) || directAdd.loading || directAdd.saving || loading || saving) return;
        directAdd.selected.clear(); directAdd.status = ''; directAdd.error = false; renderDirectAdd();
    });
    el('dictation-mistakes-add-submit').addEventListener('click', submitDirectAdd);
    el('dictation-mistakes-select-all').addEventListener('click', () => {
        if (loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !current(capture())) return;
        mistakeSelections = new Set(mistakeItems.map((item) => item.lesson_id)); renderMistakes();
    });
    el('dictation-mistakes-clear-selection').addEventListener('click', () => {
        if (loading || saving || mistakeLoading || mistakeDeleting || directAdd.loading || directAdd.saving || !current(capture())) return;
        mistakeSelections = new Set(); renderMistakes();
    });
    el('dictation-mistakes-start').addEventListener('click', startMistakes);
    el('dictation-switch').addEventListener('click', () => {
        const toggle = el('dictation-switch');
        toggle.setAttribute('aria-expanded', String(toggle.getAttribute('aria-expanded') !== 'true'));
    });
    el('dictation-add-lesson').addEventListener('click', addLesson);
    el('dictation-words').addEventListener('input', () => {
        if (loading || saving || directAdd.loading || directAdd.saving || conflict || !wordlist || !current(capture(true))) return;
        raw = el('dictation-words').value; preserveDraft(); renderWords();
        try { stateLabel(unchanged(parseWords(raw).words) ? '已保存' : '本机有修改，待保存'); }
        catch (_) { stateLabel('本机内容已保留，请检查输入'); }
    });
    el('dictation-save').addEventListener('click', save);
    el('dictation-start').addEventListener('click', start);
    el('dictation-start-selected').addEventListener('click', () => startPractice());
    el('dictation-start-flashcards').addEventListener('click', () => startPractice({ flashcards: true }));
    for (const [id, selected] of [['dictation-select-all', true], ['dictation-clear-selection', false]]) {
        el(id).addEventListener('click', () => {
            if (!active || loading || saving || mistakeDeleting || directAdd.loading || directAdd.saving || conflict || !wordlist || !current(capture(true))) return;
            try {
                const words = parseWords(raw).words, choices = practiceSelection(words);
                words.forEach((word) => choices.set(word.text, selected)); renderWords();
            } catch (error) { message(error.message, true); }
        });
    }
    el('dictation-copy-local').addEventListener('click', copyLocal);
    el('dictation-load-cloud').addEventListener('click', inspectCloud);
    el('dictation-keep-cloud').addEventListener('click', () => { if (conflict) el('dictation-discard-confirm').hidden = false; });
    el('dictation-confirm-cloud').addEventListener('click', acceptCloud);
    el('dictation-voice').addEventListener('change', () => {
        const chosen = voices.find((voice) => (voice.voiceURI || voice.name) === el('dictation-voice').value);
        if (!chosen) return;
        voicePreference = voiceIdentity(chosen);
        try { localStorage.setItem(VOICE_KEY, JSON.stringify(voicePreference)); voiceStorageReady = true; }
        catch (_) { voiceStorageReady = false; }
        detectVoices();
    });
    el('dictation-refresh-voices').addEventListener('click', () => { detectVoices(); message(voices.length ? '普通话语音已就绪，可以试听或开始默写。' : '暂未检测到普通话语音，请先在设备中添加语音。', !voices.length); });
    el('dictation-play').addEventListener('click', playCurrent);
    el('dictation-next').addEventListener('click', next);
    el('dictation-answer-show').addEventListener('click', showAnswer);
    el('dictation-answer-add').addEventListener('click', addCurrentMistake);
    el('dictation-flashcard-add').addEventListener('click', addCurrentMistake);
    el('dictation-answer-skip').addEventListener('click', hideAnswer);
    el('dictation-jump-go').addEventListener('click', jumpToWord);
    el('dictation-player-exit').addEventListener('click', backHome);
    el('dictation-resume').addEventListener('click', () => {
        if (!run || !current(capture())) return;
        message();
        if (run.completed) {
            renderFinish(); showView('finish');
            focusPracticeTitle('finish');
        } else {
            showView('player'); renderPlayer();
            focusPracticeTitle('player');
        }
    });
    el('dictation-end-run').addEventListener('click', () => finish(true));
    el('dictation-retry-selected').addEventListener('click', () => retry(false));
    el('dictation-retry-all').addEventListener('click', () => retry(true));
    el('dictation-save-mistakes').addEventListener('click', saveMistakes);
    el('dictation-finish-back').addEventListener('click', () => { if (!run?.mistakeSaveBusy) backHome(); });
    function spaceTarget(event) {
        if (!active || !run || run.completed || el('dictation-panel').hidden || el('dictation-player').hidden || document.hidden || !signedIn()
                || session().token !== boundToken || learner() !== boundStudent) return false;
        if (!(event.code === 'Space' || event.key === ' ' || event.key === 'Spacebar') || event.isComposing || event.keyCode === 229
                || event.ctrlKey || event.altKey || event.metaKey || event.shiftKey) return false;
        const target = event.target;
        if (target?.isContentEditable || target?.closest?.('input, textarea, select, [contenteditable="true"]')) return false;
        const button = target?.closest?.('button, a, summary');
        return !button || button.id === 'dictation-play' || button.id === 'dictation-next';
    }
    document.addEventListener('keydown', (event) => {
        if (!spaceTarget(event)) return;
        event.preventDefault(); event.stopPropagation(); suppressSpaceUp = true;
        if (event.repeat || run.answerBusy) return;
        if (run.answerVisible) { hideAnswer(); return; }
        if (speaking) return;
        if (run.read || run.flashcardRevealed) next(); else playCurrent();
    }, true);
    document.addEventListener('keyup', (event) => {
        if (!(event.code === 'Space' || event.key === ' ' || event.key === 'Spacebar') || !suppressSpaceUp) return;
        event.preventDefault(); event.stopPropagation(); suppressSpaceUp = false;
    }, true);
    window.addEventListener('pagehide', leaveView);
    document.addEventListener('visibilitychange', () => {
        if (document.hidden) { preserveDraft(); stopSpeech(); if (run && !run.completed) renderPlayer(); }
    });
    if (window.speechSynthesis?.addEventListener) window.speechSynthesis.addEventListener('voiceschanged', detectVoices);
    else if (window.speechSynthesis) window.speechSynthesis.onvoiceschanged = detectVoices;
    voicePreference = readVoicePreference();
    detectVoices();
    window.subjectDictation = { open, leaveView, reset };
})();
