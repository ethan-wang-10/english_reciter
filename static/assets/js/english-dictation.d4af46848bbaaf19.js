(function () {
    'use strict';

    const el = (id) => document.getElementById(id);
    if (!el('english-dictation-panel')) return;
    const PREFIX = '/subjects/english/dictation';
    const portal = () => window.englishDictationHost;
    const session = () => portal()?.getSession() || {};
    const learner = () => session().student || '';
    const requests = new Set();
    async function request(path, options = {}) {
        const controller = new AbortController(); requests.add(controller);
        try { return await portal().apiRequest(PREFIX + path, { ...options, signal: controller.signal }); }
        finally { requests.delete(controller); }
    }
    const cloneSources = (sources) => (sources || []).map((source) => ({ book_id: source.book_id,
        lesson_id: source.lesson_id, title: source.title, number: source.number, unit: source.unit }));
    const cloneWords = (words) => words.map((word) => ({ text: word.text, spoken_text: word.spoken_text || word.text,
        ...(word.sources ? { sources: cloneSources(word.sources) } : {}) }));
    let generation = 0, requestSequence = 0, lessonSequence = 0, viewSequence = 0;
    let boundStudent = '', boundToken = '', boundHostGeneration, active = false, loaded = false, loading = false, saving = false;
    let books = [], lessons = [], summaries = new Map(), expandedUnits = new Set(), initializedBooks = new Set();
    let bookId = '', lesson = null, wordlist = null, raw = '', conflict = null;
    let pendingSpoken = new Map(), spokenEditor = null;
    const practiceSelections = new Map();
    let mistakeSpokenPending = new Map(), mistakeSpokenSaving = false;
    const backupMemory = new Map();
    const VOICE_KEY = 'itorange-english-dictation-voice';
    let savedVoice = readVoicePreference();
    let run = null, voices = [], voiceChosen = false, speechEpoch = 0, speaking = false, speechMode = '', utterance = null;
    voiceChosen = !!savedVoice;
    let repeatTimer = null, watchdog = null, suppressSpaceUp = false;
    let homeMode = 'lessons', mistakeItems = [], mistakeSelections = new Set(), mistakeExpanded = new Set();
    let mistakeLoading = false, mistakeLoaded = false, mistakeDeleting = false, mistakeSequence = 0;
    let mistakeStatus = '', mistakeStatusError = false;
    let directAddOpen = false, directAddBusy = false, directAddLists = [], directAddLesson = '', directAddSelected = new Set();
    let directAddStatus = '', directAddError = false, directAddSequence = 0, directAddAcknowledged = new Map();
    let audioFetch = null, playerAudio = null, audioUrl = '', fetchTimer = null;
    let audioCapabilities = { kokoro: false, prepare: false }, capabilitiesPromise = null, capabilitiesSequence = 0;
    let prepareSnapshot = [], prepareInFlight = '', lastPrepared = '', lastPreparedAt = 0;
    let answerSequence = 0;

    function prepareAudio(words) {
        const texts = Array.from(new Set(words.map((word) => word.spoken_text || word.text).filter((text) => typeof text === 'string' && text.trim()))).slice(0, 400);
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
        void request('/audio/prepare', { method: 'POST', body: { texts } }).then(() => {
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
        const pending = request('/audio/capabilities').then((result) => {
            if (!current(ctx) || sequence !== capabilitiesSequence) return null;
            audioCapabilities = { kokoro: result?.kokoro === true, prepare: result?.prepare === true };
            if (active) {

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

    function visible() { return active && el('english-dictation-section').classList.contains('active') && !el('english-dictation-section').hidden; }

    function sourceName(source) {
        const title = `${source.number ? `${source.number}. ` : ''}${source.title || '我的清单'}`;
        if (source.unit && source.title === '默写内容') return source.unit;
        return source.unit ? `${source.unit} · ${title}` : title;
    }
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
                sources: [{ book_id: item.book_id, lesson_id: item.lesson_id, title: item.lesson.title,
                    number: item.lesson.number, unit: item.lesson.unit }] }))));
    }
    function setMistakeStatus(text, error = false) {
        mistakeStatus = text; mistakeStatusError = error;
        el('english-dictation-mistakes-status').textContent = text;
        el('english-dictation-mistakes-status').classList.toggle('english-dictation-status-error', error);
    }
    function renderMode() {
        el('english-dictation-mode-lessons').setAttribute('aria-pressed', String(homeMode === 'lessons'));
        el('english-dictation-mode-mistakes').setAttribute('aria-pressed', String(homeMode === 'mistakes'));
        el('english-dictation-lesson-workspace').hidden = homeMode !== 'lessons';
        el('english-dictation-mistakes-home').hidden = homeMode !== 'mistakes';
    }

    function node(tag, text = '', className = '') {
        const result = document.createElement(tag);
        if (text) result.textContent = text;
        if (className) result.className = className;
        return result;
    }
    function message(text = '', error = false) {
        const target = el('english-dictation-message');
        target.textContent = text;
        target.hidden = !text;
        target.classList.toggle('feedback-error', error);
        target.classList.toggle('feedback-status', !error);
    }
    function stateLabel(text) { el('english-dictation-save-state').textContent = text; }
    function capture(scoped = false) {
        return { generation, token: boundToken, student: boundStudent, hostGeneration: boundHostGeneration,
            book: scoped ? bookId : null, lesson: scoped ? lesson?.id : null };
    }
    function current(ctx) {
        return ctx.generation === generation && ctx.token === boundToken && ctx.student === boundStudent
            && ctx.token === session().token && ctx.student === learner() && ctx.hostGeneration === session().generation
            && (ctx.book === null || ctx.book === bookId) && (ctx.lesson === null || ctx.lesson === lesson?.id);
    }
    function signedIn() {
        return !!session().token && !!learner();
    }
    function backupKey(student = boundStudent, book = bookId, id = lesson?.id) {
        return `itorange-english-dictation-draft:${student}:${book}:${id}`;
    }
    function readBackup(key) { return backupMemory.has(key) ? backupMemory.get(key) : localStorage.getItem(key); }
    function normalized(text) { return String(text).normalize('NFC').trim().replace(/\s+/gu, ' '); }
    function spokenValue(value) {
        if (typeof value !== 'string' || /[\p{Cc}\p{Cf}\p{Cs}]/u.test(value)) throw new Error('朗读内容不能包含控制字符或不可见字符。');
        const result = normalized(value);
        if (!result || Array.from(result).length > 500) throw new Error('请填写 1～500 个字符的朗读内容，或点击“恢复原文”。');
        return result;
    }
    function spokenOverrides() { return Array.from(pendingSpoken, ([text, spoken_text]) => ({ text, spoken_text })); }
    function localCopy(value, overrides = spokenOverrides()) {
        return overrides.length ? `${value}\n\n朗读修正（原文不变）：\n${overrides.map((item) => `${item.text} → ${item.spoken_text}`).join('\n')}` : value;
    }
    function formatWords(words) {
        return words.map((word) => word.text).join('\n');
    }
    function parseWords(value) {
        if (value.length > 440000) throw new Error('清单内容过长，请控制在 440000 个字符以内。');
        const entries = [], seen = new Set();
        const aliases = new Map((wordlist?.words || []).map((word) => [word.text, word.spoken_text || word.text]));
        let duplicates = 0;
        for (const line of value.split(/\r?\n|\r/u)) {
            if (/[\p{Cc}\p{Cf}\p{Cs}]/u.test(line)) throw new Error('条目中不能包含控制字符或不可见字符。');
            const text = normalized(line);
            if (!text) continue;
            if (Array.from(text).length > 500) throw new Error('每行最多 500 个字符，请将过长的内容分行。');
            if (/[\p{Cc}\p{Cf}\p{Cs}]/u.test(text)) throw new Error('条目中不能包含控制字符或不可见字符。');
            if (!/[\p{L}\p{N}]/u.test(text)) throw new Error('每条至少需要一个字母、汉字或数字。');
            if (seen.has(text)) { duplicates += 1; continue; }
            seen.add(text);
            entries.push({ text, spoken_text: pendingSpoken.has(text) ? spokenValue(pendingSpoken.get(text)) : aliases.get(text) || text });
        }
        if (entries.length > 400) throw new Error('每份清单最多保存 400 条，请分组整理。');
        return { words: entries, duplicates };
    }
    function unchanged(words) {
        return !!wordlist && JSON.stringify(words) === JSON.stringify(cloneWords(wordlist.words || []));
    }
    function practiceSelection(words) {
        const key = JSON.stringify([bookId, lesson?.id]);
        if (!practiceSelections.has(key)) practiceSelections.set(key, new Map());
        const choices = practiceSelections.get(key);
        const present = new Set(words.map((word) => word.text));
        for (const text of choices.keys()) if (!present.has(text)) choices.delete(text);
        for (const word of words) if (!choices.has(word.text)) choices.set(word.text, true);
        return choices;
    }
    function selectedPracticeWords(words) {
        const choices = practiceSelection(words);
        return words.filter((word) => choices.get(word.text));
    }
    function renderPracticeControls() {
        const blocked = loading || saving || mistakeSpokenSaving || directAddBusy || !!conflict || !wordlist;
        let words = [];
        let valid = true;
        try { words = wordlist ? parseWords(raw).words : []; }
        catch (_) { valid = false; }
        const count = valid && wordlist ? selectedPracticeWords(words).length : 0;
        el('english-dictation-selection-count').textContent = valid
            ? `已选 ${count} / ${words.length} 条` : '请先修正清单内容';
        el('english-dictation-select-all').disabled = blocked || !valid || !words.length;
        el('english-dictation-clear-selection').disabled = blocked || !valid || !count;
        const cannotStart = blocked || !valid || !count;
        el('english-dictation-start-selected').disabled = cannotStart;
        el('english-dictation-start-flashcards').disabled = cannotStart;
        el('english-dictation-start').disabled = cannotStart;
        for (const input of el('english-dictation-word-preview').querySelectorAll('input[data-action="select-word"]')) {
            input.disabled = blocked;
        }
    }
    function removeBackup() {
        if (!boundStudent || !bookId || !lesson) return;
        backupMemory.set(backupKey(), null);
        try { localStorage.removeItem(backupKey()); } catch (_) { /* Cloud saving still works without local storage. */ }
    }
    function preserveDraft() {
        if (!boundStudent || !bookId || !lesson || !wordlist) return;
        try {
            if (!conflict && unchanged(parseWords(raw).words)) { removeBackup(); return true; }
        } catch (_) { /* Invalid input must remain recoverable too. */ }
        const encoded = JSON.stringify({ student: boundStudent, book_id: bookId,
                lesson_id: lesson.id, raw, base_revision: conflict?.baseRevision ?? wordlist.revision,
                spoken_overrides: spokenOverrides() });
        backupMemory.set(backupKey(), encoded);
        try {
            localStorage.setItem(backupKey(), encoded);
            return true;
        } catch (_) { stateLabel('本机空间不足，请及时保存到云端'); return false; }
    }
    function restoreDraft() {
        try {
            const draft = JSON.parse(readBackup(backupKey()) || 'null');
            if (!draft || draft.student !== boundStudent || draft.book_id !== bookId || draft.lesson_id !== lesson.id
                || typeof draft.raw !== 'string' || draft.raw.length > 440000 || !Number.isSafeInteger(draft.base_revision)
                || draft.base_revision < 0) return;
            const overrides = new Map();
            if (draft.spoken_overrides !== undefined) {
                if (!Array.isArray(draft.spoken_overrides) || draft.spoken_overrides.length > 400) return;
                for (const item of draft.spoken_overrides) {
                    if (!item || Object.keys(item).sort().join(',') !== 'spoken_text,text' || typeof item.text !== 'string' || !item.text
                            || normalized(item.text) !== item.text || Array.from(item.text).length > 500
                            || /[\p{Cc}\p{Cf}\p{Cs}]/u.test(item.text) || overrides.has(item.text)) return;
                    overrides.set(item.text, spokenValue(item.spoken_text));
                }
            }
            const cloudHints = new Map(wordlist.words.map((word) => [word.text, word.spoken_text || word.text]));
            for (const [text, hint] of overrides) if (cloudHints.get(text) === hint) overrides.delete(text);
            if (draft.raw === formatWords(wordlist.words || []) && !overrides.size) { removeBackup(); return; }
            raw = draft.raw;
            pendingSpoken = overrides;
            if (draft.base_revision !== wordlist.revision) {
                conflict = { localRaw: raw, baseRevision: draft.base_revision, cloud: wordlist, spokenOverrides: spokenOverrides() };
                message('这份清单的云端内容已更新。本机未保存的内容已保留，请先复制并对照。', true);
                stateLabel('本机内容已保留，等待对照');
            } else {
                stateLabel('已恢复本机未保存清单内容');
                message('已恢复本机尚未保存的条目，确认后点击保存。');
            }
        } catch (_) { /* A corrupt optional backup must never replace the cloud list. */ }
    }
    function renderLegacyDrafts() {
        let panel = el('english-dictation-legacy-drafts');
        if (!panel) {
            panel = node('section', '', 'english-dictation-legacy-drafts');
            panel.id = 'english-dictation-legacy-drafts'; panel.hidden = true;
            panel.setAttribute('aria-labelledby', 'english-dictation-legacy-title');
            const anchor = el('english-dictation-conflict');
            if (typeof anchor.after === 'function') anchor.after(panel);
            else el('english-dictation-editor').appendChild(panel);
        }
        panel.replaceChildren(); panel.hidden = true;
        if (!wordlist || !lesson || lesson.custom || bookId !== 'shanghai-english-grade4-term1-2026' || !/^unit-\d{2}$/u.test(lesson.id)
                || !current(capture(true))) return;
        const drafts = [];
        for (const [kind, label] of [['words', '旧单词与短语草稿'], ['sentences', '旧句子草稿']]) {
            const oldId = `${lesson.id}-${kind}`;
            try {
                const encoded = readBackup(backupKey(boundStudent, bookId, oldId));
                if (!encoded || encoded.length > 2700000) continue;
                const draft = JSON.parse(encoded);
                if (!draft || draft.student !== boundStudent || draft.book_id !== bookId || draft.lesson_id !== oldId
                        || typeof draft.raw !== 'string' || draft.raw.length > 440000 || !Number.isSafeInteger(draft.base_revision) || draft.base_revision < 0) continue;
                drafts.push({ oldId, label, raw: draft.raw, kind });
            } catch (_) { /* Leave malformed or unavailable legacy storage untouched. */ }
        }
        if (!drafts.length) return;
        const heading = node('h4', '发现旧版未保存草稿'); heading.id = 'english-dictation-legacy-title'; panel.appendChild(heading);
        panel.appendChild(node('p', '这个 Unit 已把单词和句子合为一份。以前保存到云端的内容已合并；下面是本机尚未保存的旧草稿，请先复制，再按需要补入当前清单。复制和保存新清单都不会自动删除旧草稿。'));
        for (const draft of drafts) {
            const ctx = capture(true), row = node('div', '', 'english-dictation-legacy-row');
            row.dataset.legacyLesson = draft.oldId;
            const label = node('label', draft.label); label.setAttribute('for', `english-dictation-legacy-${draft.kind}`);
            const text = node('textarea'); text.id = `english-dictation-legacy-${draft.kind}`;
            text.readOnly = true; text.setAttribute('readonly', ''); text.value = draft.raw; text.rows = 4;
            text.dataset.legacyLesson = draft.oldId;
            const copy = node('button', `复制${draft.label}`, 'english-dictation-button english-dictation-button-light');
            copy.type = 'button'; copy.dataset.legacyLesson = draft.oldId;
            copy.addEventListener('click', async () => {
                if (!current(ctx) || !panel.contains(row)) return;
                try {
                    await navigator.clipboard.writeText(draft.raw);
                    if (current(ctx) && panel.contains(row)) message('旧草稿已复制，可按需要粘贴到当前清单；原草稿仍保留在本机。');
                } catch (_) {
                    if (!current(ctx) || !panel.contains(row)) return;
                    text.focus(); text.select();
                    message('浏览器未允许自动复制，已选中旧草稿，请手动复制。原内容仍保留着。', true);
                }
            });
            row.append(label, text, copy);
            if (!draft.raw) row.appendChild(node('p', '这份旧草稿为空，可能记录了尚未保存的清空操作。请与当前内容自行核对。'));
            panel.appendChild(row);
        }
        panel.hidden = false;
    }
    function renderResume() {
        el('english-dictation-resume-banner').hidden = !run;
        el('english-dictation-end-run').hidden = !run || run.completed;
        el('english-dictation-end-run').textContent = run?.flashcards ? '结束复习' : '结束并对照';
        if (run?.flashcards) {
            el('english-dictation-resume').textContent = run.completed ? '查看上次复习' : '继续闪卡复习';
            el('english-dictation-resume-label').textContent = run.completed ? '上一轮闪卡复习已结束。'
                : `闪卡复习 · 第 ${run.index + 1} 条／共 ${run.words.length} 条`;
            return;
        }
        el('english-dictation-resume').textContent = run?.completed ? '返回上次对照' : '继续这次默写';
        if (run) el('english-dictation-resume-label').textContent = run.completed ? '上一轮已经结束，可以继续对照、保存错题或重练。'
            : `还有一轮默写未结束：第 ${run.index + 1} 条／共 ${run.words.length} 条。`;
    }
    function focusPracticeTitle(view) {
        const title = el(`english-dictation-${view}-title`);
        title.focus({ preventScroll: true });
        title.scrollIntoView?.({ block: 'start' });
    }
    function showView(name) {
        if (name !== 'player') {
            el('english-dictation-flashcard-word').hidden = true;
            el('english-dictation-flashcard-word').textContent = '';
            el('english-dictation-flashcard-add').hidden = true;
            el('english-dictation-flashcard-error').hidden = true;
            el('english-dictation-flashcard-error').textContent = '';
        }
        el('english-dictation-home').hidden = name !== 'home';
        el('english-dictation-player').hidden = name !== 'player';
        el('english-dictation-finish').hidden = name !== 'finish';
        if (name === 'home') renderResume();
    }
    function renderControls() {
        const blocked = loading || saving || mistakeSpokenSaving || directAddBusy;
        el('english-dictation-book').disabled = blocked || mistakeLoading || mistakeDeleting;
        el('english-dictation-mode-lessons').disabled = blocked;
        el('english-dictation-mode-mistakes').disabled = blocked;
        el('english-dictation-add-lesson').disabled = blocked;
        el('english-dictation-custom-title').disabled = blocked;
        el('english-dictation-custom-number').disabled = blocked;
        for (const button of el('english-dictation-lessons').querySelectorAll('button')) button.disabled = blocked;
        el('english-dictation-words').disabled = blocked || !!conflict;
        el('english-dictation-save').disabled = blocked || !!conflict || !wordlist;
        el('english-dictation-start').disabled = blocked || !!conflict || !wordlist;
        el('english-dictation-conflict').hidden = !conflict;
        el('english-dictation-keep-cloud').disabled = saving || loading;
        el('english-dictation-confirm-cloud').disabled = saving || loading;
        const catalogUpdated = !!conflict?.catalogUpdated;
        el('english-dictation-load-cloud').hidden = catalogUpdated;
        el('english-dictation-keep-cloud').hidden = catalogUpdated;
        if (catalogUpdated) el('english-dictation-discard-confirm').hidden = true;
        let refreshCatalog = el('english-dictation-refresh-catalog');
        if (!refreshCatalog) {
            refreshCatalog = node('button', '刷新教材目录（保留本机草稿）', 'english-dictation-button english-dictation-button-light');
            refreshCatalog.id = 'english-dictation-refresh-catalog'; refreshCatalog.type = 'button';
            refreshCatalog.addEventListener('click', () => {
                if (!conflict?.catalogUpdated || loading || saving || !current(capture(true))) return;
                if (preserveDraft() === false) {
                    message('本机空间不足，无法为旧稿留存备份。请先复制到笔记中保留，再手动刷新页面。', true);
                    return;
                }
                return loadBook(bookId);
            });
            el('english-dictation-conflict').appendChild(refreshCatalog);
        }
        refreshCatalog.hidden = !catalogUpdated; refreshCatalog.disabled = blocked;
        for (const control of el('english-dictation-word-preview').querySelectorAll('button, input')) control.disabled = blocked || !!conflict;
        renderPracticeControls();
        el('english-dictation-resume').disabled = directAddBusy;
        el('english-dictation-end-run').disabled = directAddBusy;
        renderMistakeControls();
    }
    function hintKey(item, word) { return JSON.stringify([item.book_id, item.lesson_id, word.text]); }
    function mistakeHintBackupKey() { return `itorange-english-dictation-mistake-spoken:${boundStudent}:${bookId}`; }
    function preserveMistakeHints() {
        try {
            const items = [];
            for (const [key, spoken_text] of mistakeSpokenPending) {
                const [book_id, lesson_id, text] = JSON.parse(key);
                if (book_id === bookId) items.push({ lesson_id, text, spoken_text });
            }
            const encoded = items.length ? JSON.stringify({ student: boundStudent, book_id: bookId, items }) : null;
            backupMemory.set(mistakeHintBackupKey(), encoded);
            if (encoded) localStorage.setItem(mistakeHintBackupKey(), encoded);
            else localStorage.removeItem(mistakeHintBackupKey());
            return true;
        } catch (_) { setMistakeStatus('本机空间不足，读音修改仍在当前页面，请及时保存到云端。', true); return false; }
    }
    function restoreMistakeHints() {
        try {
            const encoded = readBackup(mistakeHintBackupKey());
            if (!encoded || encoded.length > 2500000) return;
            const draft = JSON.parse(encoded);
            if (!draft || draft.student !== boundStudent || draft.book_id !== bookId || !Array.isArray(draft.items) || draft.items.length > 2000) return;
            const restored = [];
            for (const item of draft.items) {
                const group = mistakeItems.find((group) => group.lesson_id === item.lesson_id && group.book_id === bookId);
                const word = group?.words.find((word) => word.text === item.text);
                if (word) restored.push([hintKey(group, word), spokenValue(item.spoken_text)]);
            }
            for (const [key, hint] of restored) if (!mistakeSpokenPending.has(key)) mistakeSpokenPending.set(key, hint);
        } catch (_) { /* A damaged optional recovery copy never replaces cloud data. */ }
    }
    function validSpokenEditor(target) {
        return spokenEditor === target && visible() && current(target.ctx) && target.book === bookId
            && (target.kind !== 'list' || target.lesson === lesson?.id);
    }
    function applySpoken(target, value) {
        const hint = spokenValue(value);
        const pending = target.kind === 'list' ? pendingSpoken : mistakeSpokenPending;
        const key = target.kind === 'list' ? target.text : target.key;
        const baseline = target.kind === 'list'
            ? wordlist?.words.find((word) => word.text === target.text)?.spoken_text || target.text
            : target.originalHint;
        if (hint === baseline) pending.delete(key); else pending.set(key, hint);
        return hint;
    }
    function spokenButton(word, kind = 'list', item = null) {
        const button = node('button', '', 'english-dictation-spoken-toggle dictation-card-action dictation-card-action-edit');
        button.setAttribute('title', '修正读音');
        button.type = 'button'; button.dataset.action = 'edit-spoken'; button.dataset.word = word.text;
        if (item) button.dataset.lesson = item.lesson_id;
        button.setAttribute('aria-label', `修正 ${word.text} 的读音`);
        button.addEventListener('click', () => {
            if (loading || saving || directAddBusy || mistakeSpokenSaving || conflict && kind === 'list' || !visible() || !current(capture())) return;
            const key = item ? hintKey(item, word) : word.text;
            const pending = kind === 'list' ? pendingSpoken : mistakeSpokenPending;
            spokenEditor = { kind, key, text: word.text, rawHint: pending.get(key) || word.spoken_text || word.text,
                originalHint: word.spoken_text || word.text, previousPending: pending.get(key), hadPending: pending.has(key),
                book: item?.book_id || bookId, lesson: item?.lesson_id || lesson.id,
                ctx: capture(kind === 'list'), error: '' };
            if (kind === 'list') renderWords(); else renderMistakes();
        });
        return button;
    }
    function spokenForm(word, kind = 'list', item = null) {
        const target = spokenEditor;
        if (!target || target.kind !== kind || target.text !== word.text || !validSpokenEditor(target)
                || item && target.key !== hintKey(item, word)) return null;
        const form = node('div', '', 'english-dictation-spoken-editor');
        const label = node('label', '朗读内容（原词句保持不变）');
        const input = node('input'); input.type = 'text'; input.maxLength = 1000; input.value = target.rawHint;
        input.dataset.action = 'spoken-input'; input.dataset.word = word.text;
        input.setAttribute('aria-label', `设置 ${word.text} 的朗读内容`);
        const status = node('p', target.error || (kind === 'list' ? '保存读音会同时保存当前整份清单。' : '仅修改这份清单中的这条错题，原清单和本轮快照保留。'), 'english-dictation-note');
        status.setAttribute('role', 'status'); status.setAttribute('aria-live', 'polite');
        input.addEventListener('input', () => {
            if (!validSpokenEditor(target) || saving || mistakeSpokenSaving || conflict && kind === 'list') return;
            target.rawHint = input.value;
            try {
                applySpoken(target, target.rawHint); target.error = '';
                if (kind === 'list') { const backedUp = preserveDraft(); stateLabel(backedUp === false ? '本机空间不足，请及时保存到云端' : '读音有修改，待保存'); }
                else preserveMistakeHints();
                status.textContent = '朗读内容待保存，原词句保持不变。';
            } catch (error) { target.error = error.message; status.textContent = error.message; }
        });
        label.appendChild(input); form.append(label, status);
        const actions = node('div', '', 'english-dictation-spoken-actions');
        for (const [action, title] of [['preview-spoken', '试听当前读音'], ['save-spoken', '保存读音'], ['restore-spoken', '恢复原文'], ['cancel-spoken', '取消']]) {
            const button = node('button', title); button.type = 'button'; button.dataset.action = action; button.dataset.word = word.text;
            button.disabled = loading || saving || mistakeSpokenSaving || !!conflict && kind === 'list';
            button.addEventListener('click', async () => {
                if (!validSpokenEditor(target) || loading || saving || mistakeSpokenSaving || conflict && kind === 'list') return;
                if (action === 'cancel-spoken') {
                    const pending = kind === 'list' ? pendingSpoken : mistakeSpokenPending;
                    if (target.hadPending) pending.set(target.key, target.previousPending); else pending.delete(target.key);
                    spokenEditor = null; stopSpeech();
                    if (kind === 'list') { preserveDraft(); renderWords(); } else { preserveMistakeHints(); renderMistakes(); }
                    return;
                }
                try {
                    if (action === 'restore-spoken') target.rawHint = target.text;
                    const hint = spokenValue(target.rawHint);
                    if (action === 'preview-spoken') { speakWords({ text: target.text, spoken_text: hint }, 1, 'preview'); return; }
                    applySpoken(target, hint); target.error = '';
                    if (kind === 'list') {
                        preserveDraft();
                        const saved = await save();
                        if (!validSpokenEditor(target)) return;
                        if (saved) spokenEditor = null;
                        else target.error = '读音还未保存，输入已保留，请处理提示后重试。';
                        renderWords();
                    } else { preserveMistakeHints(); await saveMistakeSpoken(target, hint); }
                } catch (error) {
                    if (!validSpokenEditor(target)) return;
                    target.error = error.message; if (kind === 'list') renderWords(); else renderMistakes();
                }
            });
            actions.appendChild(button);
        }
        input.disabled = loading || saving || mistakeSpokenSaving || !!conflict && kind === 'list';
        form.appendChild(actions); return form;
    }
    async function saveMistakeSpoken(target, hint) {
        mistakeSpokenSaving = true; renderControls(); renderMistakes();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { items: [{ book_id: target.book,
                lesson_id: target.lesson, words: [{ text: target.text, spoken_text: hint }] }] } });
            if (!validSpokenEditor(target)) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count)
                    || result.added_count < 0 || result.existing_count < 0 || result.added_count + result.existing_count !== 1) throw new Error('读音保存结果未确认，请重试。');
            mistakeItems = mistakeItems.map((group) => group.book_id === target.book && group.lesson_id === target.lesson
                ? { ...group, words: group.words.map((word) => word.text === target.text ? { ...word, spoken_text: hint } : word) } : group);
            mistakeSpokenPending.delete(target.key); preserveMistakeHints(); spokenEditor = null;
            setMistakeStatus('这条错题的读音已保存，原词句和本轮默写快照保持不变。');
            prepareAudio([{ text: target.text, spoken_text: hint }]);
        } catch (error) { if (validSpokenEditor(target)) target.error = error.message || '读音尚未保存，请重试。'; }
        finally {
            if (current(target.ctx) && bookId === target.book) { mistakeSpokenSaving = false; renderMistakes(); renderControls(); }
        }
    }
    function renderWords() {
        const container = el('english-dictation-word-preview');
        container.replaceChildren();
        try {
            const result = parseWords(raw);
            const choices = wordlist ? practiceSelection(result.words) : new Map();
            el('english-dictation-word-count').textContent = `${result.words.length} 条不同内容${result.duplicates ? `，已合并 ${result.duplicates} 个重复项` : ''} · 每份清单最多 400 条`;
            for (const word of result.words) {
                const ctx = capture(true);
                const chip = node('div', '', 'english-dictation-word-chip');
                const choice = node('label', '', 'english-dictation-word-choice');
                const checkbox = node('input'); checkbox.type = 'checkbox';
                checkbox.dataset.action = 'select-word'; checkbox.dataset.word = word.text;
                checkbox.checked = choices.get(word.text);
                checkbox.setAttribute('aria-label', `默写 ${word.text}`);
                const label = node('span', word.text);
                if (word.text.length > 14) label.classList.add('study-phrase');
                if (word.spoken_text !== word.text) label.appendChild(node('small', `朗读：${word.spoken_text}`));
                choice.append(checkbox, label);
                checkbox.addEventListener('change', () => {
                    if (!visible() || loading || saving || mistakeSpokenSaving || directAddBusy || conflict || !current(ctx)
                            || !container.contains(chip)) return;
                    practiceSelection(parseWords(raw).words).set(word.text, checkbox.checked);
                    renderPracticeControls();
                });
                const play = node('button', '', 'dictation-card-action dictation-card-action-play');
                play.setAttribute('title', '试听');
                play.type = 'button';
                play.setAttribute('aria-label', `试听 ${word.text}`);
                play.addEventListener('click', () => {
                    if (!visible() || loading || saving || !current(ctx)) return;
                    speakWords(word, 1, 'preview');
                });
                chip.append(choice, play, spokenButton(word));
                const form = spokenForm(word); if (form) chip.appendChild(form);
                container.appendChild(chip);
            }
        } catch (error) { el('english-dictation-word-count').textContent = error.message; }
        renderPracticeControls();
    }
    function unitLabel(unit) {
        const label = node('span', '', 'english-dictation-unit-label');
        const parts = /^(Unit\s+\d+)\s*(?:[·:：–—-]\s*)?(.*)$/iu.exec(unit);
        if (parts) {
            label.appendChild(node('strong', parts[1], 'english-dictation-unit-number'));
            if (parts[2]) label.appendChild(node('small', parts[2], 'english-dictation-unit-topic'));
        } else label.textContent = unit;
        return label;
    }
    function renderDirectory() {
        const container = el('english-dictation-lessons');
        for (const details of container.querySelectorAll('details')) {
            const key = details.dataset.unit;
            if (details.open) expandedUnits.add(key); else expandedUnits.delete(key);
        }
        container.replaceChildren();
        const groups = new Map();
        for (const item of lessons) {
            if (!item.custom && /^unit-\d{2}$/u.test(item.id) && item.unit) {
                const button = node('button', '', 'english-dictation-unit-button');
                button.type = 'button'; button.dataset.lessonId = item.id;
                button.setAttribute('aria-label', `选择 ${sourceName(item)}`);
                button.setAttribute('aria-pressed', String(lesson?.id === item.id));
                const count = summaries.get(item.id)?.word_count || 0;
                button.append(unitLabel(item.unit), node('small', count ? `${count} 条` : '待录入', 'english-dictation-unit-count'));
                button.addEventListener('click', () => selectLesson(item));
                container.appendChild(button);
                continue;
            }
            const group = item.custom ? '我的其他清单' : item.unit || '清单目录';
            if (!groups.has(group)) groups.set(group, []);
            groups.get(group).push(item);
        }
        for (const [unit, items] of groups) {
            const details = node('details', '', 'english-dictation-unit');
            const unitKey = `${bookId}:${unit}`;
            details.dataset.unit = unitKey;
            details.open = expandedUnits.has(unitKey);
            const unitContext = capture(), unitBook = bookId;
            details.addEventListener('toggle', () => {
                if (!current(unitContext) || unitBook !== bookId || !container.contains(details)) return;
                if (details.open) expandedUnits.add(unitKey); else expandedUnits.delete(unitKey);
            });
            const summary = node('summary');
            summary.append(unitLabel(unit), node('span', `${items.length} 份`, 'english-dictation-unit-count'));
            details.appendChild(summary);
            for (const item of items) {
                const button = node('button', '', 'english-dictation-lesson');
                button.type = 'button';
                const title = `${item.number ? `${item.number} ` : ''}${item.title}`;
                button.setAttribute('aria-label', `选择清单 ${sourceName(item)}`);
                button.dataset.lessonId = item.id;
                button.setAttribute('aria-pressed', String(lesson?.id === item.id));
                button.appendChild(node('span', title));
                const count = summaries.get(item.id)?.word_count || 0;
                button.appendChild(node('small', count ? `${count} 条` : '待录入'));
                button.addEventListener('click', () => selectLesson(item));
                details.appendChild(button);
            }
            container.appendChild(details);
        }
        renderControls();
    }
    function renderEditor() {
        el('english-dictation-select-prompt').hidden = !!wordlist;
        el('english-dictation-editor').hidden = !wordlist;
        el('english-dictation-lesson-title').textContent = lesson ? sourceName(lesson) : '';
        el('english-dictation-words').value = raw;
        el('english-dictation-cloud-preview').hidden = true;
        el('english-dictation-cloud-preview').textContent = '';
        el('english-dictation-discard-confirm').hidden = true;
        renderLegacyDrafts();
        renderWords();
        renderControls();
    }
    function renderMistakeControls() {
        const blocked = loading || saving || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || directAddBusy;
        const selected = mistakeItems.filter((item) => mistakeSelections.has(item.lesson_id));
        const count = mistakeRunWords().length;
        el('english-dictation-mistakes-refresh').disabled = blocked || !bookId;
        el('english-dictation-mistakes-select-all').disabled = blocked || !mistakeItems.length;
        el('english-dictation-mistakes-clear-selection').disabled = blocked || !selected.length;
        el('english-dictation-mistakes-start').disabled = blocked || !mistakeLoaded || !count;
        el('english-dictation-mistakes-selection').textContent = `已选 ${selected.length} 份清单，共 ${count} 条朗读内容（相同条目与读法合并）`;
        for (const input of el('english-dictation-mistakes-groups').querySelectorAll('input')) input.disabled = blocked;
        for (const button of el('english-dictation-mistakes-groups').querySelectorAll('button')) button.disabled = blocked;
        el('english-dictation-mistakes-add').disabled = blocked || !bookId;
        renderDirectAddControls();
    }
    function clearDirectAdd() {
        directAddSequence += 1; directAddOpen = false; directAddBusy = false; directAddLists = []; directAddLesson = '';
        directAddSelected = new Set(); directAddStatus = ''; directAddError = false; directAddAcknowledged = new Map();
        renderDirectAdd();
    }
    function directAddCurrent(ctx) {
        return current(ctx) && visible() && homeMode === 'mistakes' && directAddOpen && ctx.book === bookId
            && ctx.view === viewSequence && ctx.sequence === directAddSequence;
    }
    function directAddCapture() { return { ...capture(), book: bookId, view: viewSequence, sequence: directAddSequence }; }
    function directAddExisting(lessonId = directAddLesson) {
        return new Set([...(mistakeItems.find((item) => item.book_id === bookId && item.lesson_id === lessonId)?.words || []).map((word) => word.text),
            ...(directAddAcknowledged.get(lessonId) || [])]);
    }
    function directAddAvailable() {
        const existing = directAddExisting();
        return (directAddLists.find((item) => item.lesson_id === directAddLesson)?.words || []).filter((word) => !existing.has(word.text));
    }
    function renderDirectAddControls() {
        const blocked = directAddBusy || loading || saving || mistakeLoading || mistakeDeleting || mistakeSpokenSaving;
        const available = directAddAvailable(), count = available.filter((word) => directAddSelected.has(word.text)).length;
        el('english-dictation-mistakes-add-lesson').disabled = blocked || !directAddLists.length;
        el('english-dictation-mistakes-add-select-all').disabled = blocked || !available.length;
        el('english-dictation-mistakes-add-clear').disabled = blocked || !count;
        el('english-dictation-mistakes-add-submit').disabled = blocked || !count;
        el('english-dictation-mistakes-add-close').disabled = directAddBusy;
        el('english-dictation-mistakes-add-submit').textContent = directAddBusy ? '正在处理…' : '加入错题本';
        el('english-dictation-mistakes-add-count').textContent = `已选 ${count} 条`;
        for (const input of el('english-dictation-mistakes-add-words').querySelectorAll('input')) input.disabled = blocked || input.dataset.existing === 'true';
    }
    function renderDirectAdd() {
        el('english-dictation-mistakes-add-panel').hidden = !directAddOpen;
        const select = el('english-dictation-mistakes-add-lesson'); select.replaceChildren();
        for (const item of directAddLists) { const option = node('option', `${sourceName(item.lesson)}（${item.words.length} 条）`); option.value = item.lesson_id; select.appendChild(option); }
        select.value = directAddLesson;
        const words = el('english-dictation-mistakes-add-words'); words.replaceChildren();
        const source = directAddLists.find((item) => item.lesson_id === directAddLesson), existing = directAddExisting();
        if (source) for (const word of source.words) {
            const row = node('label', '', 'english-dictation-direct-word'), input = node('input');
            input.type = 'checkbox'; input.value = word.text; input.dataset.existing = String(existing.has(word.text));
            input.checked = directAddSelected.has(word.text) && !existing.has(word.text);
            input.setAttribute('aria-label', existing.has(word.text) ? `${word.text}，已加入本清单错题本` : `添加 ${word.text}`);
            const text = node('span', word.text);
            const savedWord = existing.has(word.text) ? mistakeItems.find((item) => item.book_id === bookId && item.lesson_id === directAddLesson)?.words.find((item) => item.text === word.text) : null;
            const spoken = existing.has(word.text) ? savedWord?.spoken_text : word.spoken_text;
            if (spoken && spoken !== word.text) text.appendChild(node('small', `朗读：${spoken}`));
            if (existing.has(word.text)) { row.classList.add('english-dictation-direct-existing'); text.appendChild(node('small', '已加入，保留原读音')); }
            const ctx = directAddCapture();
            input.addEventListener('change', () => {
                if (!directAddCurrent(ctx) || directAddBusy || !words.contains(row) || directAddExisting().has(word.text)) return;
                if (input.checked) directAddSelected.add(word.text); else directAddSelected.delete(word.text);
                renderDirectAddControls();
            });
            row.append(input, text); words.appendChild(row);
        }
        const status = el('english-dictation-mistakes-add-status'); status.textContent = directAddStatus;
        status.classList.toggle('english-dictation-status-error', directAddError);
        renderDirectAddControls();
    }
    function applyDirectMistakes(result, requestedBook) {
        if (!Array.isArray(result.items) || result.items.some((item) => item.book_id !== requestedBook || !item.lesson?.id || !Array.isArray(item.words))) throw new Error('错题本读取结果不完整，请重试。');
        mistakeItems = result.items.filter((item) => item.words.length).map((item) => ({ ...item, lesson: { ...item.lesson }, words: cloneWords(item.words) }));
        restoreMistakeHints(); mistakeLoaded = true;
        mistakeSelections = new Set(Array.from(mistakeSelections).filter((id) => mistakeItems.some((item) => item.lesson_id === id)));
        setMistakeStatus(mistakeItems.length ? `共 ${mistakeItems.length} 份清单，${mistakeItems.reduce((sum, item) => sum + item.words.length, 0)} 条错题。展开清单可查看或移除条目。` : '');
    }
    async function openDirectAdd() {
        if (directAddBusy || loading || saving || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || !visible() || homeMode !== 'mistakes' || !current(capture()) || !bookId) return;
        stopSpeech(); directAddSequence += 1; directAddOpen = true; directAddBusy = true; directAddLists = [];
        directAddLesson = ''; directAddSelected = new Set(); directAddAcknowledged = new Map(); directAddStatus = '正在读取已保存清单…'; directAddError = false;
        renderDirectAdd(); renderControls();
        const ctx = directAddCapture();
        try {
            const [lists, directory, notebook] = await Promise.all([request(`/wordlists?book_id=${encodeURIComponent(ctx.book)}`),
                request(`/lessons?book_id=${encodeURIComponent(ctx.book)}`), request(`/mistakes?book_id=${encodeURIComponent(ctx.book)}`)]);
            if (!directAddCurrent(ctx)) return;
            if (!Array.isArray(lists.items) || !Array.isArray(directory.items)) throw new Error('已保存清单读取结果不完整，请重试。');
            applyDirectMistakes(notebook, ctx.book);
            directAddLists = directory.items.flatMap((meta) => {
                const saved = lists.items.find((item) => item.book_id === ctx.book && item.lesson_id === meta.id);
                return saved && Number.isSafeInteger(saved.revision) && saved.revision > 0 && Array.isArray(saved.words) && saved.words.length
                    ? [{ book_id: ctx.book, lesson_id: meta.id, lesson: { ...meta }, words: cloneWords(saved.words) }] : [];
            });
            directAddLesson = directAddLists.some((item) => item.lesson_id === lesson?.id) ? lesson.id : directAddLists[0]?.lesson_id || '';
            directAddStatus = directAddLists.length ? '勾选要加入的内容；已加入本清单错题本的条目不能重复选择。' : '还没有保存过内容的清单，请先在课文或 Unit 中录入并保存。';
            renderMistakes();
        } catch (error) { if (directAddCurrent(ctx)) { directAddStatus = `${error.message || '暂时无法读取。'} 请关闭后重新点击“直接添加”重试。`; directAddError = true; } }
        finally { if (directAddCurrent(ctx)) { directAddBusy = false; renderDirectAdd(); renderControls(); } }
    }
    async function submitDirectAdd() {
        if (directAddBusy || loading || saving || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || !directAddCurrent(directAddCapture())) return;
        const source = directAddLists.find((item) => item.lesson_id === directAddLesson);
        const selected = directAddAvailable().filter((word) => directAddSelected.has(word.text));
        if (!source || !selected.length) return;
        const ctx = directAddCapture(), words = selected.map((word) => ({ text: word.text, spoken_text: word.spoken_text || word.text }));
        directAddBusy = true; directAddStatus = '正在加入错题本…'; directAddError = false; renderDirectAdd(); renderControls();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { preserve_existing: true,
                items: [{ book_id: ctx.book, lesson_id: source.lesson_id, words }] } });
            if (!directAddCurrent(ctx)) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count) || result.added_count < 0 || result.existing_count < 0
                    || result.added_count + result.existing_count !== words.length) throw new Error('加入结果未确认，请重试；重复提交不会覆盖已有读音。');
            const acknowledged = directAddAcknowledged.get(source.lesson_id) || new Set();
            words.forEach((word) => acknowledged.add(word.text)); directAddAcknowledged.set(source.lesson_id, acknowledged);
            directAddSelected.clear();
            directAddStatus = `已加入错题本：新增 ${result.added_count} 条，已有 ${result.existing_count} 条；已有读音保持不变。`;
            try {
                const notebook = await request(`/mistakes?book_id=${encodeURIComponent(ctx.book)}`);
                if (!directAddCurrent(ctx)) return;
                applyDirectMistakes(notebook, ctx.book);
            } catch (_) { if (directAddCurrent(ctx)) { mistakeLoaded = false; directAddStatus += ' 分组暂未刷新，请点击“刷新错题本”核对。'; directAddError = true; } }
            if (directAddCurrent(ctx)) renderMistakes();
        } catch (error) { if (directAddCurrent(ctx)) { directAddStatus = `${error.message || '暂时未能加入错题本。'} 勾选仍保留，请重试。`; directAddError = true; } }
        finally { if (directAddCurrent(ctx)) { directAddBusy = false; renderDirectAdd(); renderControls(); } }
    }
    function renderMistakes() {
        const container = el('english-dictation-mistakes-groups');
        for (const details of container.querySelectorAll('details')) {
            if (details.open) mistakeExpanded.add(details.dataset.lesson); else mistakeExpanded.delete(details.dataset.lesson);
        }
        container.replaceChildren();
        const total = mistakeItems.reduce((sum, item) => sum + item.words.length, 0);
        el('english-dictation-mistakes-count').textContent = mistakeLoaded ? `(${total})` : '';
        el('english-dictation-mistakes-empty').hidden = !mistakeLoaded || mistakeLoading || !!total;
        for (const item of mistakeItems) {
            const details = node('details', '', 'english-dictation-mistake-group');
            const key = `${item.book_id}:${item.lesson_id}`;
            details.dataset.lesson = key;
            details.open = mistakeExpanded.has(key);
            const summary = node('summary');
            const label = node('label', '', 'english-dictation-mistake-lesson');
            const checkbox = node('input'); checkbox.type = 'checkbox'; checkbox.value = item.lesson_id;
            checkbox.checked = mistakeSelections.has(item.lesson_id);
            checkbox.setAttribute('aria-label', `选择${sourceName(item.lesson)}的错题加入本轮`);
            checkbox.addEventListener('click', (event) => { event.stopPropagation(); });
            checkbox.addEventListener('change', () => {
                if (mistakeLoading || mistakeDeleting || !current(capture())) return;
                if (checkbox.checked) mistakeSelections.add(item.lesson_id); else mistakeSelections.delete(item.lesson_id);
                renderMistakeControls();
            });
            label.append(checkbox, node('span', sourceName(item.lesson)));
            summary.append(label, node('small', `${item.words.length} 条`));
            details.appendChild(summary);
            const chips = node('div', '', 'english-dictation-mistake-words');
            for (const word of item.words) {
                const chip = node('div', '', 'english-dictation-word-chip');
                const text = node('span', word.text);
                if (word.spoken_text && word.spoken_text !== word.text) text.appendChild(node('small', `朗读：${word.spoken_text}`));
                const remove = node('button', '×', 'english-dictation-remove-mistake');
                remove.type = 'button';
                remove.setAttribute('aria-label', `从${sourceName(item.lesson)}移除 ${word.text}`);
                remove.setAttribute('title', `从错题本移除“${word.text}”`);
                remove.addEventListener('click', () => removeMistake(item, word));
                chip.append(text, spokenButton(word, 'mistake', item), remove);
                const form = spokenForm(word, 'mistake', item); if (form) chip.appendChild(form);
                chips.appendChild(chip);
            }
            details.appendChild(chips); container.appendChild(details);
        }
        setMistakeStatus(mistakeStatus, mistakeStatusError);
        renderDirectAdd();
        renderMistakeControls();
    }
    async function loadMistakes() {
        if (!bookId || directAddBusy || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || !current(capture())) return;
        const ctx = capture(), requestedBook = bookId, sequence = ++mistakeSequence;
        mistakeLoading = true;
        setMistakeStatus('正在读取错题本…'); renderMistakeControls(); renderControls();
        try {
            const result = await request(`/mistakes?book_id=${encodeURIComponent(requestedBook)}`);
            if (!current(ctx) || requestedBook !== bookId || sequence !== mistakeSequence) return;
            if (!Array.isArray(result.items) || result.items.some((item) => item.book_id !== requestedBook || !item.lesson?.id || !Array.isArray(item.words))) throw new Error('错题本读取结果不完整，请点击刷新重试。');
            mistakeItems = result.items.filter((item) => item.words.length).map((item) => ({ ...item, lesson: { ...item.lesson }, words: cloneWords(item.words) }));
            restoreMistakeHints();
            mistakeSelections = new Set(Array.from(mistakeSelections).filter((id) => mistakeItems.some((item) => item.lesson_id === id)));
            mistakeLoaded = true;
            setMistakeStatus(mistakeItems.length ? `共 ${mistakeItems.length} 份清单，${mistakeItems.reduce((sum, item) => sum + item.words.length, 0)} 条错题。展开清单可查看或移除条目。` : '');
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
        if (loading || saving || directAddBusy || mistakeSpokenSaving || !current(capture())) return;
        preserveDraft(); stopSpeech(); if (homeMode !== mode) clearDirectAdd(); homeMode = mode; renderMode();
        if (mode === 'mistakes') await loadMistakes();
    }
    async function removeMistake(item, word) {
        if (loading || saving || directAddBusy || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || !active || !current(capture()) || item.book_id !== bookId) return;
        const ctx = capture(), requestedBook = item.book_id;
        mistakeDeleting = true;
        setMistakeStatus(`正在从${sourceName(item.lesson)}移除“${word.text}”…`); renderControls();
        try {
            const result = await request(`/mistakes/${encodeURIComponent(item.book_id)}/${encodeURIComponent(item.lesson_id)}`, {
                method: 'DELETE', body: { words: [word.text] },
            });
            if (!current(ctx) || requestedBook !== bookId) return;
            if (!Number.isInteger(result.removed_count) || result.removed_count < 0) throw new Error('移除结果未确认，请再次点击该条目的 × 重试。');
            mistakeItems = mistakeItems.map((group) => group.lesson_id === item.lesson_id
                ? { ...group, words: group.words.filter((entry) => entry.text !== word.text) } : group).filter((group) => group.words.length);
            if (!mistakeItems.some((group) => group.lesson_id === item.lesson_id)) mistakeSelections.delete(item.lesson_id);
            mistakeSpokenPending.delete(hintKey(item, word)); preserveMistakeHints();
            if (spokenEditor?.kind === 'mistake' && spokenEditor.key === hintKey(item, word)) spokenEditor = null;
            if (run) for (const entry of run.words) for (const source of entry.sources || []) {
                if (source.book_id === item.book_id && source.lesson_id === item.lesson_id && entry.text === word.text) run.savedMistakes.delete(sourceKey(source, entry));
            }
            setMistakeStatus(`已从${sourceName(item.lesson)}移除“${word.text}”。原清单内容仍可继续默写。`);
        } catch (error) { if (current(ctx) && requestedBook === bookId) setMistakeStatus(`${error.message || '暂时未能移除。'} 请再点该条目旁的 × 重试。`, true); }
        finally { if (current(ctx) && requestedBook === bookId) { mistakeDeleting = false; renderMistakes(); renderControls(); } }
    }
    function playbackSettings() {
        return { repetitions: Number(el('english-dictation-repetitions').value) === 1 ? 1 : 2,
            shuffled: el('english-dictation-shuffle').checked, voiceURI: el('english-dictation-voice').value,
            voiceExplicit: voiceChosen, voicePreference: savedVoice ? { ...savedVoice } : null,
            voiceSnapshot: voiceChosen && savedVoice && !preferredVoice(savedVoice) ? null
                : selectedVoice(voiceChosen ? el('english-dictation-voice').value : '', savedVoice) };
    }
    function startMistakes() {
        if (loading || saving || directAddBusy || mistakeLoading || mistakeDeleting || mistakeSpokenSaving || !mistakeLoaded || !active || !current(capture())) return;
        const words = mistakeRunWords();
        if (!words.length) { setMistakeStatus('先勾选至少一份有错题的清单，再开始复习。', true); return; }
        makeRun(words, { ...playbackSettings(), title: '错题本复习', kind: 'mistakes', book_id: bookId, lesson_id: null,
            number: null, lessonCount: mistakeItems.filter((item) => mistakeSelections.has(item.lesson_id)).length });
    }
    async function loadBook(nextBook) {
        clearDirectAdd();
        preserveDraft();
        stopSpeech();
        bookId = nextBook;
        lesson = null;
        wordlist = null;
        raw = '';
        conflict = null;
        pendingSpoken = new Map(); spokenEditor = null;
        lessons = [];
        summaries = new Map();
        mistakeSequence += 1; mistakeItems = []; mistakeSelections = new Set();
        mistakeLoaded = false; mistakeLoading = false; mistakeDeleting = false; mistakeStatus = ''; mistakeStatusError = false;
        loading = true;
        el('english-dictation-book').value = bookId;
        const book = books.find((item) => item.id === bookId);
        el('english-dictation-edition').textContent = book ? [book.edition, book.catalog_note || book.source_note || book.description || ''].filter(Boolean).join(' · ') : '';
        renderDirectory(); renderEditor(); renderMistakes(); renderMode();
        const ctx = capture(true), sequence = ++requestSequence;
        try {
            const [directory, lists] = await Promise.all([
                request(`/lessons?book_id=${encodeURIComponent(bookId)}`),
                request(`/wordlists?book_id=${encodeURIComponent(bookId)}`),
            ]);
            if (!current(ctx) || sequence !== requestSequence) return;
            lessons = Array.isArray(directory.items) ? directory.items : [];
            if (bookId === 'english-custom-dictation' && !initializedBooks.has(bookId)) {
                for (const item of lessons.filter((entry) => entry.id === 'default-list')) expandedUnits.add(`${bookId}:${item.unit || '清单目录'}`);
            }
            initializedBooks.add(bookId);
            summaries = new Map((lists.items || []).map((item) => [item.lesson_id, item]));
            message(lessons.length ? '' : '这本教材暂时没有清单，可以添加自己的清单。');
        } catch (error) {
            if (current(ctx) && sequence === requestSequence) {
                loaded = false;
                message(error.message || '清单目录暂时未能读取，请重新打开生词默写。', true);
            }
        } finally {
            if (current(ctx) && sequence === requestSequence) { loading = false; renderDirectory(); renderControls(); }
        }
        if (current(ctx) && sequence === requestSequence && homeMode === 'mistakes') await loadMistakes();
        else if (current(ctx) && sequence === requestSequence && bookId === 'english-custom-dictation') {
            const defaultList = lessons.find((item) => item.id === 'default-list');
            if (defaultList) await selectLesson(defaultList);
        }
    }
    async function selectLesson(item) {
        if (loading || saving || directAddBusy || mistakeSpokenSaving || !signedIn() || !item) return;
        preserveDraft(); stopSpeech();
        lesson = item;
        wordlist = null; raw = ''; conflict = null;
        pendingSpoken = new Map(); spokenEditor = null;
        loading = true;
        message(); stateLabel('正在读取…'); renderEditor(); renderDirectory();
        const ctx = capture(true), sequence = ++lessonSequence;
        try {
            const data = await request(`/wordlists/${encodeURIComponent(bookId)}/${encodeURIComponent(item.id)}`);
            if (!current(ctx) || sequence !== lessonSequence) return;
            if (!data.wordlist || !Array.isArray(data.wordlist.words) || !Number.isSafeInteger(data.wordlist.revision)) throw new Error('清单内容读取结果不完整，请重试。');
            wordlist = data.wordlist;
            raw = formatWords(wordlist.words);
            summaries.set(item.id, wordlist);
            stateLabel(wordlist.revision ? '已保存' : '还没有条目');
            restoreDraft();
        } catch (error) {
            if (current(ctx) && sequence === lessonSequence) message(error.message || '清单内容暂时未能读取，请重新选择清单。', true);
        } finally {
            if (current(ctx) && sequence === lessonSequence) {
                loading = false; renderEditor(); renderDirectory();
                if (wordlist && active && !el('english-dictation-home').hidden && homeMode === 'lessons') {
                    el('english-dictation-switch').setAttribute('aria-expanded', 'false');
                    const title = el('english-dictation-lesson-title');
                    title.focus({ preventScroll: true });
                    title.scrollIntoView?.({ block: 'nearest' });
                }
            }
        }
    }
    async function save() {
        if (!wordlist || loading || saving || directAddBusy || mistakeSpokenSaving || conflict || !signedIn()) return false;
        let parsed;
        try { parsed = parseWords(raw); }
        catch (error) { preserveDraft(); message(error.message, true); return false; }
        if (unchanged(parsed.words)) {
            removeBackup(); stateLabel(wordlist.revision ? '已保存' : '还没有条目'); prepareAudio(parsed.words); return true;
        }
        preserveDraft();
        const ctx = capture(true), sentRaw = raw, sentWords = cloneWords(parsed.words), sentSpoken = JSON.stringify(spokenOverrides());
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
            if (raw === sentRaw && JSON.stringify(spokenOverrides()) === sentSpoken) { raw = formatWords(wordlist.words); pendingSpoken.clear(); removeBackup(); }
            else preserveDraft();
            stateLabel(raw === formatWords(wordlist.words) ? '已保存' : '本机有修改，待保存');
            message(parsed.duplicates ? `清单内容已保存，重复条目已合并，共 ${wordlist.words.length} 个。` : '清单内容已保存。');
            prepareAudio(wordlist.words);
            return true;
        } catch (error) {
            if (!current(ctx)) return false;
            if (error.status === 409) {
                conflict = { localRaw: raw, spokenOverrides: spokenOverrides(), baseRevision: wordlist.revision, cloud: null, catalogUpdated: error.code === 'catalog_updated' };
                stateLabel(conflict.catalogUpdated ? '目录已更新，本机草稿已保留' : '本机内容已保留，等待对照');
                message(conflict.catalogUpdated
                    ? '教材已改为每个 Unit 一份清单。当前输入已保留，请先复制需要的内容，再刷新教材目录；进入对应 Unit 后也可查看旧版草稿恢复区。'
                    : '另一页面已经更新这份清单内容。你的输入已留在本机，请先复制并对照云端清单内容。', true);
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
        if (!conflict || conflict.catalogUpdated || loading || saving) return null;
        const ctx = capture(true), original = conflict;
        loading = true; renderControls();
        try {
            const result = await request(`/wordlists/${encodeURIComponent(bookId)}/${encodeURIComponent(lesson.id)}`);
            if (!current(ctx) || conflict !== original) return null;
            if (!result.wordlist || !Array.isArray(result.wordlist.words) || !Number.isSafeInteger(result.wordlist.revision)) throw new Error('云端清单内容暂未读取完整，请重试。');
            conflict.cloud = result.wordlist;
            el('english-dictation-cloud-preview').textContent = localCopy(formatWords(result.wordlist.words),
                result.wordlist.words.filter((word) => word.spoken_text && word.spoken_text !== word.text)) || '（云端清单内容为空）';
            el('english-dictation-cloud-preview').hidden = false;
            return result.wordlist;
        } catch (error) { if (current(ctx)) message(error.message || '暂时无法读取云端清单内容，本机内容仍保留着。', true); return null; }
        finally { if (current(ctx)) { loading = false; renderControls(); } }
    }
    async function copyLocal() {
        if (!conflict) return;
        const original = localCopy(conflict.localRaw, conflict.spokenOverrides || spokenOverrides()), ctx = capture(true);
        try {
            await navigator.clipboard.writeText(original);
            if (current(ctx)) message('本机清单内容已复制，可以粘贴到笔记中保留。');
        } catch (_) {
            if (!current(ctx)) return;
            const preview = el('english-dictation-cloud-preview');
            preview.textContent = original;
            preview.hidden = false;
            message('浏览器未允许自动复制。本机清单内容已显示在下方，请选中文字复制。', true);
        }
    }
    async function acceptCloud() {
        if (!conflict || conflict.catalogUpdated || loading || saving) return;
        const ctx = capture(true), original = conflict;
        // Re-read immediately before accepting so the editor receives the latest revision.
        const latest = await inspectCloud();
        if (!latest || !current(ctx) || conflict !== original) return;
        wordlist = latest;
        summaries.set(lesson.id, wordlist);
        raw = formatWords(wordlist.words);
        pendingSpoken.clear(); spokenEditor = null;
        conflict = null; removeBackup();
        stateLabel('已载入云端清单内容'); message('已使用云端清单内容，可以继续编辑。');
        renderEditor(); renderDirectory();
    }
    async function addLesson() {
        if (loading || saving || directAddBusy || mistakeSpokenSaving || !bookId || !signedIn()) return;
        const title = normalized(el('english-dictation-custom-title').value);
        const numberRaw = el('english-dictation-custom-number').value.trim();
        const number = numberRaw ? Number(numberRaw) : null;
        if (!title || Array.from(title).length > 80) { message('请填写 1～80 字的清单名称。', true); return; }
        if (numberRaw && (!Number.isInteger(number) || number < 1 || number > 999)) { message('序号请填写 1～999 的整数，也可以留空。', true); return; }
        preserveDraft();
        const ctx = capture(true);
        loading = true; renderControls(); message();
        let created = null;
        try {
            const result = await request('/lessons', { method: 'POST', body: { book_id: bookId, title, number } });
            if (!current(ctx)) return;
            if (!result.lesson?.id) throw new Error('清单添加结果未确认，请重试。');
            created = result.lesson;
            if (!lessons.some((item) => item.id === created.id)) lessons.push(created);
            el('english-dictation-custom-title').value = '';
            el('english-dictation-custom-number').value = '';
            expandedUnits.add(`${bookId}:我的其他清单`);
        } catch (error) { if (current(ctx)) message(error.message || '暂时未能添加清单，请重试。', true); }
        finally { if (current(ctx)) { loading = false; renderDirectory(); } }
        if (created && current(ctx)) await selectLesson(created);
    }

    function englishVoice(voice) { return /^en(?:-|$)/iu.test(String(voice.lang || '').replace(/_/g, '-')); }
    function readVoicePreference() {
        try {
            const encoded = localStorage.getItem(VOICE_KEY);
            if (!encoded || encoded.length > 8192) return null;
            const choice = JSON.parse(encoded);
            if (!choice || !englishVoice(choice) || typeof choice.voiceURI !== 'string' || choice.voiceURI.length > 2000
                    || typeof choice.name !== 'string' || !choice.name || choice.name.length > 2000
                    || typeof choice.lang !== 'string' || choice.lang.length > 80) return null;
            return { voiceURI: choice.voiceURI, name: choice.name, lang: choice.lang };
        } catch (_) { return null; }
    }
    function preferredVoice(preference) {
        if (!preference) return null;
        return voices.find((voice) => preference.voiceURI && voice.voiceURI === preference.voiceURI)
            || voices.find((voice) => voice.name === preference.name
                && String(voice.lang).replace(/_/g, '-').toLowerCase() === preference.lang.replace(/_/g, '-').toLowerCase()) || null;
    }
    function chooseVoice() {
        const chosen = voices.find((voice) => (voice.voiceURI || voice.name) === el('english-dictation-voice').value);
        if (!chosen) return;
        voiceChosen = true;
        savedVoice = { voiceURI: chosen.voiceURI || chosen.name, name: chosen.name, lang: chosen.lang };
        try { localStorage.setItem(VOICE_KEY, JSON.stringify(savedVoice)); } catch (_) { /* Keep this page's selection. */ }
    }
    function voiceRank(voice) {
        const name = voice.name || '';
        const natural = /samantha|\balex\b|\bdaniel\b|google.*english|microsoft|natural|enhanced|premium/iu.test(name);
        const novelty = /\b(albert|bahh|bells|boing|bubbles|cellos|hysterical|jester|junior|organ|trinoids|whisper|zarvox)\b|bad news|good news/iu.test(name);
        return (natural ? 250 : 0) - (novelty ? 500 : 0)
            + (/^en-us$/iu.test(voice.lang || '') ? 100 : 0) + (voice.localService ? 10 : 0) + (voice.default ? 1 : 0);
    }
    function detectVoices() {
        const selected = el('english-dictation-voice').value;
        try { voices = (window.speechSynthesis?.getVoices() || []).filter(englishVoice).sort((a, b) => voiceRank(b) - voiceRank(a)); }
        catch (_) { voices = []; }
        const select = el('english-dictation-voice'); select.replaceChildren();
        if (voices.length) {
            for (const voice of voices) {
                const option = node('option', `${voice.name}（${voice.lang}）`); option.value = voice.voiceURI || voice.name; select.appendChild(option);
            }
            const preferred = preferredVoice(savedVoice);
            select.value = preferred ? preferred.voiceURI || preferred.name
                : voiceChosen && voices.some((voice) => (voice.voiceURI || voice.name) === selected) ? selected : voices[0].voiceURI || voices[0].name;
        } else {
            const option = node('option', '未检测到设备英语语音'); option.value = ''; select.appendChild(option); select.value = '';
        }
        select.disabled = !voices.length;
        el('english-dictation-voice').closest?.('details')?.classList.toggle('study-voice-unavailable', !voices.length && !audioCapabilities.kokoro);
        el('english-dictation-voice-status').textContent = voices.length
            ? '优先使用英语朗读；需要时使用所选设备英语语音备用。始终按正常语速播放。'
            : '优先使用英语朗读。设备暂时没有英语备用语音，可在系统中添加 English 语音后重新检测。';
    }
    function selectedVoice(uri, preference = null) { return preferredVoice(preference) || voices.find((voice) => (voice.voiceURI || voice.name) === uri) || voices[0] || null; }
    function releaseAudio() {
        const audio = playerAudio; playerAudio = null;
        if (audio) { audio.onended = null; audio.onerror = null; try { audio.pause(); } catch (_) { /* Already stopped. */ } }
        if (audioUrl) { try { URL.revokeObjectURL(audioUrl); } catch (_) { /* Optional cleanup. */ } audioUrl = ''; }
    }
    function stopSpeech() {
        const interruptedPlayer = speaking && speechMode === 'player';
        speechEpoch += 1;
        clearTimeout(repeatTimer); clearTimeout(watchdog); clearTimeout(fetchTimer);
        repeatTimer = null; watchdog = null; fetchTimer = null;
        if (audioFetch) { audioFetch.abort(); audioFetch = null; }
        if (utterance) { utterance.onend = null; utterance.onerror = null; }
        utterance = null; releaseAudio(); speaking = false; speechMode = '';
        if (interruptedPlayer && run) { run.read = false; run.status = '播放已暂停，点播放重听本项'; }
        try { window.speechSynthesis?.cancel(); } catch (_) { /* No speech queue. */ }
    }
    function cancelRequests() { for (const controller of requests) controller.abort(); requests.clear(); }
    function canContinue() {
        return run.read || (run.flashcards ? run.flashcardRevealed : run.answerViewed.has(run.index));
    }
    function renderPlayer() {
        if (!run) return;
        const { flashcards, flashcardRevealed } = run;
        const player = el('english-dictation-player');
        player.dataset.practice = flashcards ? 'flashcards' : 'dictation';
        el('english-dictation-player-title').textContent = flashcards ? '英语闪卡复习' : run.kind === 'mistakes' ? '英语错题复习' : '英语纸笔默写';
        el('english-dictation-position').textContent = flashcards
            ? `第 ${run.index + 1} 张 / 共 ${run.words.length} 张` : `第 ${run.index + 1} 条 / 共 ${run.words.length} 条`;
        const progress = el('english-dictation-progress');
        progress.max = run.words.length;
        progress.value = flashcards ? run.answerViewed.size : run.heard.size;
        progress.setAttribute('aria-label', flashcards ? '闪卡复习进度' : '默写条目进度');
        const word = el('english-dictation-flashcard-word');
        word.hidden = !flashcardRevealed || player.hidden || run.completed;
        word.textContent = word.hidden ? '' : run.words[run.index].text;
        word.classList.toggle('study-long', word.textContent.length > 18);
        const status = el('english-dictation-play-status');
        status.hidden = run.answerVisible || (flashcardRevealed && run.read);
        status.textContent = run.status || (run.read ? '写好后，继续下一条' : '准备默写');
        el('english-dictation-player-instruction').hidden = flashcards;
        player.dataset.speaking = String(speaking);
        el('english-dictation-player-instruction').textContent = run.answerVisible
            ? '按空格先收起答案，留在本条；想继续也可以点“下一条”。' : '在纸上写好后，按空格或点“下一条”。';
        el('english-dictation-player-settings').textContent = `正常语速 · 每条 ${run.repetitions} 遍${run.shuffled ? ' · 已打乱顺序' : ''}`;
        el('english-dictation-session-count').textContent = flashcards
            ? `已复习 ${progress.value} 张` : `已听完 ${progress.value} 条`;
        el('english-dictation-play').textContent = speaking ? '朗读中' : run.read ? '再听一遍' : '播放本项';
        el('english-dictation-play').disabled = speaking || run.answerBusy;
        const nextButton = el('english-dictation-next'), last = run.index === run.words.length - 1;
        nextButton.disabled = speaking || run.answerBusy || !canContinue();
        nextButton.textContent = flashcards
            ? (!flashcardRevealed ? '显示原文' : last ? '完成复习' : '下一张')
            : (last ? '完成并对照' : '下一条');
        nextButton.dataset.action = flashcards && !flashcardRevealed ? 'reveal' : last ? 'finish' : 'advance';
        el('english-dictation-player-exit').disabled = !!run.answerBusy;
        const jump = el('english-dictation-jump-index'); jump.min = '1'; jump.max = String(run.words.length);
        if (jump.dataset.runIndex !== String(run.index)) { jump.value = String(run.index + 1); jump.dataset.runIndex = String(run.index); }
        jump.disabled = !!run.answerBusy; el('english-dictation-jump-go').disabled = !!run.answerBusy;
        el('english-dictation-answer-show').hidden = flashcards;
        el('english-dictation-answer-show').disabled = !!run.answerBusy;
        el('english-dictation-answer-show').textContent = run.answerVisible ? '收起当前答案' : '查看当前答案';
        el('english-dictation-answer-show').setAttribute('aria-expanded', String(!!run.answerVisible));
        renderCurrentAnswer();
    }
    function clearCurrentAnswer() {
        answerSequence += 1;
        if (run) { run.answerVisible = false; run.answerBusy = false; run.answerMessage = ''; run.answerError = false; }
        el('english-dictation-answer').hidden = true; el('english-dictation-answer-text').textContent = '';
        el('english-dictation-answer-status').textContent = '';
    }
    function renderCurrentAnswer() {
        const shown = !!run && run.answerVisible && !run.completed;
        el('english-dictation-answer').hidden = !shown;
        el('english-dictation-answer-text').textContent = shown ? run.words[run.index].text : '';
        const status = el('english-dictation-answer-status'); status.textContent = shown ? run.answerMessage : '';
        status.classList.toggle('english-dictation-status-error', !!run?.answerError);
        const word = run?.words[run.index], sources = word?.sources || [];
        const saved = !!sources.length && sources.every((source) => run.savedMistakes.has(sourceKey(source, word)));
        const addLabel = run?.answerBusy ? '正在加入…' : saved ? '已加入错题本' : run?.answerError ? '重试加入错题本' : '加入错题本';
        el('english-dictation-answer-add').disabled = !shown || !!run.answerBusy || saved;
        el('english-dictation-answer-add').textContent = addLabel;
        const flashcardAdd = el('english-dictation-flashcard-add');
        flashcardAdd.hidden = el('english-dictation-flashcard-word').hidden;
        flashcardAdd.disabled = flashcardAdd.hidden || run.answerBusy || saved;
        flashcardAdd.textContent = addLabel;
        flashcardAdd.dataset.saved = String(saved);
        const flashcardError = el('english-dictation-flashcard-error');
        flashcardError.hidden = flashcardAdd.hidden || !run.answerError;
        flashcardError.textContent = flashcardError.hidden ? '' : run.answerMessage;
        el('english-dictation-answer-skip').disabled = !shown || !!run.answerBusy;
        el('english-dictation-answer-skip').textContent = saved ? '收起答案' : '暂不加入';
    }
    function showCurrentAnswer() {
        if (!run || run.flashcards || run.completed || run.answerBusy || !visible() || !current(capture())) return;
        if (run.answerVisible) { clearCurrentAnswer(); renderPlayer(); return; }
        stopSpeech(); answerSequence += 1; run.answerVisible = true; run.answerViewed.add(run.index);
        run.answerMessage = '这条需要加入错题本吗？只有点击“加入错题本”才会保存。'; run.answerError = false;
        renderPlayer();
    }
    async function addCurrentAnswer() {
        if (!run || run.completed || run.answerBusy || !visible() || el('english-dictation-player').hidden || !current(capture())) return;
        if (!(run.flashcards ? run.flashcardRevealed : run.answerVisible)) return;
        const target = run, index = run.index, ctx = capture(), view = viewSequence, action = answerSequence;
        const word = run.words[index], groups = new Map();
        for (const source of word.sources || []) {
            if (run.savedMistakes.has(sourceKey(source, word))) continue;
            const key = JSON.stringify([source.book_id, source.lesson_id]);
            if (!groups.has(key)) groups.set(key, { book_id: source.book_id, lesson_id: source.lesson_id, words: [{ text: word.text, spoken_text: word.spoken_text || word.text }] });
        }
        const items = Array.from(groups.values());
        if (!items.length && word.sources?.length && word.sources.every((source) => run.savedMistakes.has(sourceKey(source, word)))) return;
        if (!items.length) { run.answerError = true; run.answerMessage = '这条内容没有可新增的课文来源，或已经加入错题本。'; renderPlayer(); return; }
        if (items.length > 100) { run.answerError = true; run.answerMessage = '这条内容的来源较多，请回错题本分清单添加。'; renderPlayer(); return; }
        const valid = () => current(ctx) && visible() && run === target && !target.completed && target.index === index && view === viewSequence && action === answerSequence;
        run.answerBusy = true; run.answerError = false; run.answerMessage = '正在加入错题本…'; renderPlayer();
        try {
            const result = await request('/mistakes', { method: 'POST', body: { preserve_existing: true, items } });
            if (!valid()) return;
            if (!Number.isInteger(result.added_count) || !Number.isInteger(result.existing_count) || result.added_count < 0 || result.existing_count < 0
                    || result.added_count + result.existing_count !== items.length) throw new Error('加入结果未确认，请重试。');
            for (const source of word.sources || []) target.savedMistakes.add(sourceKey(source, word));
            target.answerMessage = `已加入错题本：新增 ${result.added_count} 条，已有 ${result.existing_count} 条；已有读音保持不变。`;
            if (items.some((item) => item.book_id === bookId)) mistakeLoaded = false;
        } catch (error) {
            if (!valid()) return;
            target.answerError = true; target.answerMessage = `${error.message || '暂时未能加入错题本。'} 当前答案保留着，请重试。`;
        } finally { if (valid()) { target.answerBusy = false; renderPlayer(); } }
    }
    function jumpToItem() {
        if (!run || run.completed || run.answerBusy || !visible() || !current(capture())) return;
        const target = Number(el('english-dictation-jump-index').value);
        if (!Number.isInteger(target) || target < 1 || target > run.words.length) { message(`请填写 1～${run.words.length} 之间的条目序号。`, true); return; }
        stopSpeech(); clearCurrentAnswer(); run.index = target - 1; run.read = false; run.flashcardRevealed = false;
        el('english-dictation-jump-index').value = String(target);
        run.status = run.flashcards ? `已到第 ${run.index + 1} 张` : `已到第 ${run.index + 1} 条`; message(); renderPlayer();
        focusPracticeTitle('player');
    }
    function speakWords(word, repetitions, mode) {
        if (!visible() || !current(capture()) || (mode === 'player' && (!run || run.completed || el('english-dictation-player').hidden))) return;
        if (speaking && mode === 'player') return;
        stopSpeech(); portal()?.stopOtherSpeech?.();
        speaking = true; speechMode = mode;
        const epoch = speechEpoch, ctx = capture(), running = run;
        const text = word.spoken_text || word.text;
        let completed = 0, fallbackStarted = false;
        if (mode === 'player') { run.read = false; run.status = '正在准备朗读…'; renderPlayer(); }
        else message('正在准备试听…');
        const valid = () => epoch === speechEpoch && current(ctx) && visible()
            && (mode !== 'player' || run === running && !run.completed && !el('english-dictation-player').hidden);
        function status(text) { if (mode === 'player' && valid()) { run.status = text; renderPlayer(); } }
        function fail(detail = '') {
            if (!valid()) return;
            stopSpeech();
            if (mode === 'player' && run === running) { run.read = false; run.status = '这次未能读完，请点播放重试'; renderPlayer(); }
            message(detail || '英语朗读没有正常读完，当前位置已保留。请检查设备声音后点播放重试。', true);
        }
        function done() {
            if (!valid()) return;
            clearTimeout(repeatTimer); clearTimeout(watchdog); clearTimeout(fetchTimer);
            repeatTimer = null; watchdog = null; fetchTimer = null;
            if (utterance) { utterance.onend = null; utterance.onerror = null; }
            utterance = null; releaseAudio(); speaking = false; speechMode = ''; speechEpoch += 1;
            if (mode === 'player') {
                run.read = true; run.heard.add(run.index);
                run.status = run.flashcards ? '想好怎么拼了吗？' : '朗读完成';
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
            const chosen = mode === 'player' ? run.voiceSnapshot || selectedVoice(run.voiceExplicit ? run.voiceURI : '', run.voicePreference)
                : selectedVoice(voiceChosen ? el('english-dictation-voice').value : '', savedVoice);
            if (mode === 'player' && chosen && !run.voiceSnapshot) run.voiceSnapshot = chosen;
            if (!window.speechSynthesis || !window.SpeechSynthesisUtterance || !chosen) {
                fail('英语朗读暂时不可用，设备也没有英语备用语音。当前位置已保留，请稍后重试或添加 English 语音。'); return;
            }
            message('正在使用设备英语语音，按正常语速朗读。');
            function speakOne() {
                if (!valid()) return;
                const spoken = new window.SpeechSynthesisUtterance(text); utterance = spoken;
                spoken.voice = chosen; spoken.lang = chosen.lang || 'en-US'; spoken.rate = 1; spoken.pitch = 1; spoken.volume = 1;
                spoken.onend = () => {
                    if (!valid() || utterance !== spoken) return;
                    spoken.onend = null; spoken.onerror = null; utterance = null; readingEnded(speakOne);
                };
                spoken.onerror = () => { if (valid() && utterance === spoken) fail(); };
                watchdog = setTimeout(() => { if (utterance === spoken) fail(); }, 120000);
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
                    watchdog = setTimeout(() => { if (playerAudio === audio && audioPass === pass) fallback(); }, 120000);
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
                const response = await fetch('/api/subjects/english/dictation/audio', {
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
        void fetchAudio();
    }
    function makeRun(words, settings) {
        stopSpeech();
        el('english-dictation-jump-index').dataset.runIndex = '';
        let snapshot = cloneWords(words);
        if (settings.shuffled) {
            for (let i = snapshot.length - 1; i > 0; i -= 1) {
                const j = Math.floor(Math.random() * (i + 1));
                [snapshot[i], snapshot[j]] = [snapshot[j], snapshot[i]];
            }
        }
        clearCurrentAnswer();
        run = { ...settings, flashcards: !!settings.flashcards, flashcardRevealed: false,
            words: snapshot, index: 0, read: false, heard: new Set(), visited: new Set(), answerViewed: new Set(), checked: new Set(),
            answerVisible: false, answerBusy: false, answerMessage: '', answerError: false,
            savedMistakes: new Set(settings.savedMistakes || []), mistakeSaveBusy: false, saveError: false, saveMessage: '',
            completed: false, status: '准备默写' };
        prepareAudio(snapshot);
        message(); showView('player'); renderPlayer();
        focusPracticeTitle('player');
        if (run.flashcards) playCurrent();
    }
    async function startPractice({ saveFirst = false, flashcards = false } = {}) {
        if (loading || saving || directAddBusy || mistakeSpokenSaving || !wordlist || conflict || !visible()) return;
        let selected;
        try { selected = selectedPracticeWords(parseWords(raw).words); }
        catch (error) { preserveDraft(); message(error.message, true); return; }
        if (!selected.length) { message('请先勾选至少一条需要默写的内容。', true); return; }
        const ctx = capture(true), startingView = viewSequence;
        const chosen = new Set(selected.map((word) => word.text));
        if (saveFirst) {
            if (!await save() || !current(ctx) || startingView !== viewSequence || !visible()) return;
            selected = wordlist.words.filter((word) => chosen.has(word.text));
        } else preserveDraft();
        if (!selected.length) { message('所选内容已变化，请重新勾选后开始。', true); return; }
        const source = { book_id: bookId, lesson_id: lesson.id, title: lesson.title, number: lesson.number, unit: lesson.unit };
        const words = cloneWords(selected).map((word) => ({ ...word, sources: cloneSources([source]) }));
        makeRun(words, { ...playbackSettings(), flashcards, number: lesson.number, title: sourceName(source), kind: 'lesson',
            book_id: source.book_id, lesson_id: source.lesson_id });
    }
    function start() { return startPractice({ saveFirst: true }); }
    function playCurrent() {
        if (!run || run.completed || run.answerBusy || speaking || !visible() || el('english-dictation-player').hidden || !current(capture())) return;
        if (run.flashcards) message();
        clearCurrentAnswer(); run.visited.add(run.index); speakWords(run.words[run.index], run.repetitions, 'player');
    }
    function next() {
        if (!run || run.completed || run.answerBusy || speaking || !canContinue()
                || !visible() || el('english-dictation-player').hidden || !current(capture())) return;
        if (run.flashcards && !run.flashcardRevealed) {
            run.flashcardRevealed = true;
            run.answerViewed.add(run.index);
            renderPlayer();
            return;
        }
        if (run.index === run.words.length - 1) { finish(false); return; }
        clearCurrentAnswer();
        run.index += 1; run.read = false; run.flashcardRevealed = false; run.status = '正在准备下一项…';
        renderPlayer(); playCurrent();
    }
    function finish(early) {
        if (!run || !current(capture())) return;
        if (run.answerBusy) return;
        stopSpeech(); clearCurrentAnswer(); run.completed = true; run.early = !!early;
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
        el('english-dictation-save-mistakes').disabled = busy || !selected.length || !pending.length;
        el('english-dictation-save-mistakes').textContent = busy ? '正在加入…' : selected.length && !pending.length ? '已加入错题本'
            : run.saveError ? '重试加入错题本' : '加入错题本';
        el('english-dictation-mistakes-save-state').textContent = run.saveMessage || (!selected.length ? '尚未选择错题'
            : pending.length ? `已勾选 ${selected.length} 条，点击“加入错题本”才会保存。` : `所选 ${selected.length} 条已加入错题本。`);
        el('english-dictation-mistakes-save-state').classList.toggle('english-dictation-status-error', run.saveError);
        el('english-dictation-retry-selected').disabled = busy || !selected.length;
        el('english-dictation-retry-all').disabled = busy;
        el('english-dictation-finish-back').disabled = busy;
        for (const input of el('english-dictation-review-list').querySelectorAll('input')) input.disabled = busy || !run.heard.has(Number(input.value));
    }
    function renderFinish() {
        if (!run) return;
        const list = el('english-dictation-review-list'); list.replaceChildren();
        const { flashcards } = run;
        el('english-dictation-finish').dataset.practice = flashcards ? 'flashcards' : 'dictation';
        el('english-dictation-finish-title').textContent = flashcards ? (run.early ? '闪卡复习已结束' : '闪卡复习完成') : '本轮对照与再练';
        for (const id of ['finish-eyebrow', 'finish-instruction', 'review-list', 'finish-mistakes', 'retry-selected']) {
            el(`english-dictation-${id}`).hidden = flashcards;
        }
        if (flashcards) {
            el('english-dictation-finish-label').textContent = `${run.title} · 已复习 ${run.answerViewed.size} / ${run.words.length} 条`;
            renderFinishControls();
            return;
        }
        el('english-dictation-finish-label').textContent = `${run.title}${run.kind === 'mistakes' ? ` · ${run.lessonCount} 份清单` : ''} · 本轮共 ${run.words.length} 条，已完整听过 ${run.heard.size} 条${run.early ? '，本轮已提前结束' : ''}。未练或未听完的条目已标明，仅供对照。`;
        for (const [index, word] of run.words.entries()) {
            const label = node('label', '', 'english-dictation-review-word');
            const checkbox = node('input'); checkbox.type = 'checkbox'; checkbox.value = String(index);
            checkbox.checked = run.checked.has(index);
            checkbox.setAttribute('aria-label', `将“${word.text}”标为本次错题`);
            const heard = run.heard.has(index);
            checkbox.disabled = !heard || run.mistakeSaveBusy;
            label.classList.toggle('english-dictation-word-unheard', !heard);
            checkbox.addEventListener('change', () => {
                if (!run || run.mistakeSaveBusy || !run.heard.has(index) || !current(capture())) return;
                if (checkbox.checked) run.checked.add(index); else run.checked.delete(index);
                run.saveMessage = ''; run.saveError = false; renderFinishControls();
            });
            const text = node('span', word.text);
            text.appendChild(node('small', (word.sources || []).map(sourceName).join('、'), 'english-dictation-review-origin'));
            if (!heard) text.appendChild(node('small', run.answerViewed.has(index) ? '已查看答案，未听完；不能在本轮勾选标错'
                : run.visited.has(index) ? '未听完，不能标错' : '未练／已跳过，不能在本轮勾选标错', 'english-dictation-review-origin'));
            label.append(checkbox, text); list.appendChild(label);
        }
        renderFinishControls();
    }
    async function saveMistakes() {
        if (!run?.completed || run.mistakeSaveBusy || !active || !current(capture())) return;
        const selected = selectedReviewWords(), items = pendingMistakeGroups();
        if (!selected.length || !items.length) return;
        const total = items.reduce((sum, item) => sum + item.words.length, 0);
        if (total > 2000 || items.length > 100 || items.some((item) => item.words.length > 2000)) {
            run.saveError = true; run.saveMessage = '一次最多保存 2000 条清单错题、100 份清单，每份清单最多 2000 条。勾选已保留，请减少本次选择后分批保存。'; renderFinishControls(); return;
        }
        if (selected.some((word) => !word.sources?.length)) {
            run.saveError = true; run.saveMessage = '部分条目缺少清单来源，尚未保存。请返回对应清单重新默写。'; renderFinishControls(); return;
        }
        const ctx = capture(), target = run;
        const sentKeys = selected.flatMap((word) => (word.sources || []).map((source) => sourceKey(source, word)));
        run.mistakeSaveBusy = true; run.saveError = false; run.saveMessage = '正在保存错题，请稍候…'; renderFinishControls();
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
            voiceExplicit: run.voiceExplicit, voiceSnapshot: run.voiceSnapshot, voicePreference: run.voicePreference ? { ...run.voicePreference } : null,
            kind: run.kind, book_id: run.book_id, lesson_id: run.lesson_id, lessonCount: run.lessonCount, savedMistakes: run.savedMistakes });
    }
    function backHome() { if (run?.answerBusy) return; stopSpeech(); clearCurrentAnswer(); showView('home'); renderControls(); }
    function leaveView() { preserveDraft(); clearDirectAdd(); clearCurrentAnswer(); viewSequence += 1; active = false; stopSpeech(); cancelRequests(); showView('home'); }
    function reset() {
        clearDirectAdd();
        clearCurrentAnswer();
        el('english-dictation-jump-index').dataset.runIndex = '';
        preserveDraft(); active = false; stopSpeech(); cancelRequests();
        audioCapabilities = { kokoro: false, prepare: false }; capabilitiesPromise = null; capabilitiesSequence += 1;
        prepareSnapshot = []; prepareInFlight = ''; lastPrepared = ''; lastPreparedAt = 0;
        generation += 1; requestSequence += 1; lessonSequence += 1; viewSequence += 1;
        boundStudent = ''; boundToken = ''; boundHostGeneration = undefined; loaded = false; loading = false; saving = false;
        books = []; lessons = []; summaries = new Map(); expandedUnits = new Set(); initializedBooks = new Set();
        bookId = ''; lesson = null; wordlist = null; raw = ''; conflict = null; run = null; voiceChosen = !!savedVoice;
        pendingSpoken = new Map(); spokenEditor = null; mistakeSpokenPending = new Map(); mistakeSpokenSaving = false;
        practiceSelections.clear();
        mistakeSequence += 1; homeMode = 'lessons'; mistakeItems = []; mistakeSelections = new Set(); mistakeExpanded = new Set();
        mistakeLoading = false; mistakeLoaded = false; mistakeDeleting = false; mistakeStatus = ''; mistakeStatusError = false;
        el('english-dictation-book').replaceChildren(); el('english-dictation-lessons').replaceChildren();
        el('english-dictation-edition').textContent = ''; el('english-dictation-review-list').replaceChildren();
        el('english-dictation-custom-title').value = ''; el('english-dictation-custom-number').value = '';
        el('english-dictation-finish-label').textContent = ''; el('english-dictation-player-title').textContent = '';
        el('english-dictation-mistakes-save-state').textContent = '尚未选择错题';
        el('english-dictation-mistakes-save-state').classList.remove('english-dictation-status-error');
        el('english-dictation-save-mistakes').textContent = '加入错题本'; el('english-dictation-save-mistakes').disabled = true;
        el('english-dictation-repetitions').value = '2'; el('english-dictation-shuffle').checked = false;
        suppressSpaceUp = false; message(); stateLabel(''); showView('home'); renderMode(); renderMistakes(); renderEditor();
    }
    async function open() {
        if (!signedIn()) { reset(); return; }
        if (boundStudent !== learner() || boundToken !== session().token || boundHostGeneration !== session().generation) {
            reset(); boundStudent = learner(); boundToken = session().token; boundHostGeneration = session().generation;
        }
        clearDirectAdd(); clearCurrentAnswer(); stopSpeech(); viewSequence += 1; active = true; showView('home'); renderMode(); detectVoices();
        checkAudioCapabilities();
        if (loaded || loading) { if (loaded && homeMode === 'mistakes') await loadMistakes(); return; }
        const ctx = capture(), sequence = ++requestSequence;
        loading = true; renderControls();
        try {
            const result = await request('/books');
            if (!current(ctx) || sequence !== requestSequence) return;
            books = Array.isArray(result.items) ? result.items : [];
            el('english-dictation-book').replaceChildren();
            for (const book of books) {
                const option = node('option', book.title); option.value = book.id; el('english-dictation-book').appendChild(option);
            }
            loaded = true; loading = false;
            if (books.length) await loadBook((books.find((book) => book.id === 'shanghai-english-grade4-term1-2026') || books[0]).id);
            else message('教材目录暂未准备好，请稍后再来。');
        } catch (error) { if (current(ctx)) message(error.message || '教材暂未能读取，请重新打开生词默写。', true); }
        finally { if (current(ctx)) { loading = false; renderControls(); } }
    }

    el('english-dictation-words').maxLength = 440000;
    el('english-dictation-book').addEventListener('change', () => { if (!loading && !saving && !directAddBusy && !mistakeLoading && !mistakeDeleting && !mistakeSpokenSaving) return loadBook(el('english-dictation-book').value); });
    el('english-dictation-mode-lessons').addEventListener('click', () => setMode('lessons'));
    el('english-dictation-mode-mistakes').addEventListener('click', () => setMode('mistakes'));
    el('english-dictation-mistakes-refresh').addEventListener('click', loadMistakes);
    el('english-dictation-mistakes-add').addEventListener('click', openDirectAdd);
    el('english-dictation-mistakes-add-close').addEventListener('click', () => { if (!directAddBusy) clearDirectAdd(); });
    el('english-dictation-mistakes-add-lesson').addEventListener('change', () => {
        if (directAddBusy || !directAddCurrent(directAddCapture())) return;
        directAddLesson = el('english-dictation-mistakes-add-lesson').value;
        directAddSelected.clear(); directAddStatus = ''; directAddError = false; renderDirectAdd();
    });
    el('english-dictation-mistakes-add-select-all').addEventListener('click', () => {
        if (directAddBusy || !directAddCurrent(directAddCapture())) return;
        directAddSelected = new Set(directAddAvailable().map((word) => word.text)); renderDirectAdd();
    });
    el('english-dictation-mistakes-add-clear').addEventListener('click', () => {
        if (directAddBusy || !directAddCurrent(directAddCapture())) return;
        directAddSelected.clear(); renderDirectAdd();
    });
    el('english-dictation-mistakes-add-submit').addEventListener('click', submitDirectAdd);

    el('english-dictation-mistakes-select-all').addEventListener('click', () => {
        if (loading || saving || mistakeLoading || mistakeDeleting || !current(capture())) return;
        mistakeSelections = new Set(mistakeItems.map((item) => item.lesson_id)); renderMistakes();
    });
    el('english-dictation-mistakes-clear-selection').addEventListener('click', () => {
        if (loading || saving || mistakeLoading || mistakeDeleting || !current(capture())) return;
        mistakeSelections = new Set(); renderMistakes();
    });
    el('english-dictation-mistakes-start').addEventListener('click', startMistakes);
    el('english-dictation-switch').addEventListener('click', () => {
        const toggle = el('english-dictation-switch');
        toggle.setAttribute('aria-expanded', String(toggle.getAttribute('aria-expanded') !== 'true'));
    });
    el('english-dictation-add-lesson').addEventListener('click', addLesson);
    el('english-dictation-words').addEventListener('input', () => {
        if (loading || saving || directAddBusy || mistakeSpokenSaving || conflict || !wordlist || !current(capture(true))) return;
        raw = el('english-dictation-words').value;
        try { const present = new Set(parseWords(raw).words.map((word) => word.text)); for (const text of pendingSpoken.keys()) if (!present.has(text)) pendingSpoken.delete(text); } catch (_) { /* Keep corrections while invalid text is being fixed. */ }
        const backedUp = preserveDraft(); renderWords();
        try { stateLabel(backedUp === false ? '本机空间不足，请及时保存到云端' : unchanged(parseWords(raw).words) ? '已保存' : '本机有修改，待保存'); }
        catch (_) { stateLabel(backedUp === false ? '本机空间不足，检查输入后请及时保存' : '本机内容已保留，请检查输入'); }
    });
    el('english-dictation-save').addEventListener('click', save);
    el('english-dictation-start').addEventListener('click', start);
    el('english-dictation-start-selected').addEventListener('click', () => startPractice());
    el('english-dictation-start-flashcards').addEventListener('click', () => startPractice({ flashcards: true }));
    function selectPractice(all) {
        if (loading || saving || directAddBusy || mistakeSpokenSaving || conflict || !wordlist || !visible()) return;
        try {
            const words = parseWords(raw).words;
            const choices = practiceSelection(words);
            for (const word of words) choices.set(word.text, all);
            renderWords();
        } catch (error) { message(error.message, true); }
    }
    el('english-dictation-select-all').addEventListener('click', () => selectPractice(true));
    el('english-dictation-clear-selection').addEventListener('click', () => selectPractice(false));
    el('english-dictation-copy-local').addEventListener('click', copyLocal);
    el('english-dictation-load-cloud').addEventListener('click', inspectCloud);
    el('english-dictation-keep-cloud').addEventListener('click', () => { if (conflict) el('english-dictation-discard-confirm').hidden = false; });
    el('english-dictation-confirm-cloud').addEventListener('click', acceptCloud);
    el('english-dictation-voice').addEventListener('change', chooseVoice);
    el('english-dictation-refresh-voices').addEventListener('click', () => { detectVoices(); message(voices.length ? '设备英语备用语音已就绪，可以试听或开始默写。' : '设备暂时没有英语备用语音，仍可尝试正常英语朗读。'); });
    el('english-dictation-play').addEventListener('click', playCurrent);
    el('english-dictation-next').addEventListener('click', next);
    el('english-dictation-answer-show').addEventListener('click', showCurrentAnswer);
    el('english-dictation-answer-add').addEventListener('click', addCurrentAnswer);
    el('english-dictation-flashcard-add').addEventListener('click', addCurrentAnswer);
    el('english-dictation-answer-skip').addEventListener('click', () => { if (!run?.answerBusy) { clearCurrentAnswer(); renderPlayer(); } });
    el('english-dictation-jump-go').addEventListener('click', jumpToItem);
    el('english-dictation-player-exit').addEventListener('click', backHome);
    el('english-dictation-resume').addEventListener('click', () => {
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
    el('english-dictation-end-run').addEventListener('click', () => finish(true));
    el('english-dictation-retry-selected').addEventListener('click', () => retry(false));
    el('english-dictation-retry-all').addEventListener('click', () => retry(true));
    el('english-dictation-save-mistakes').addEventListener('click', saveMistakes);
    el('english-dictation-finish-back').addEventListener('click', () => { if (!run?.mistakeSaveBusy) backHome(); });
    function spaceTarget(event) {
        if (!visible() || !run || run.completed || el('english-dictation-panel').hidden || el('english-dictation-player').hidden || document.hidden || !current(capture())) return false;
        if (!(event.code === 'Space' || event.key === ' ' || event.key === 'Spacebar') || event.isComposing || event.keyCode === 229
                || event.ctrlKey || event.altKey || event.metaKey || event.shiftKey) return false;
        const target = event.target;
        if (target?.isContentEditable || target?.closest?.('input, textarea, select, [contenteditable="true"]')) return false;
        const button = target?.closest?.('button, a, summary');
        return !button || button.id === 'english-dictation-play' || button.id === 'english-dictation-next';
    }
    document.addEventListener('keydown', (event) => {
        if (!spaceTarget(event)) return;
        event.preventDefault(); event.stopPropagation(); suppressSpaceUp = true;
        if (event.repeat || run.answerBusy) return;
        if (run.answerVisible) { clearCurrentAnswer(); renderPlayer(); return; }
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
    detectVoices();
    window.englishDictation = { open, leaveView, reset };
})();
