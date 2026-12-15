const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const prefix = '/subjects/english/dictation';
const bookId = 'english-custom-dictation';
const wordPath = (lesson = 'default-list') => `${prefix}/wordlists/${bookId}/${lesson}`;
const settle = () => new Promise(setImmediate);
const clone = (value) => value === undefined ? undefined : JSON.parse(JSON.stringify(value));

function deferred() {
    let resolve, reject;
    const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
    return { promise, resolve, reject };
}

function englishDictationUI({ storage = new Map(), isParent = false, voices, capabilities = { kokoro: false, prepare: false }, words = ['apple', 'Where is my schoolbag?'], revision = 1, mistakes = [], mistakeStore = new Map(), books: requestedBooks } = {}) {
    const html = fs.readFileSync(path.join(__dirname, 'static/index.html'), 'utf8');
    const source = fs.readFileSync(path.join(__dirname, 'static/js/english-dictation.js'), 'utf8');
    const elements = new Map(), timers = new Map();
    let timerId = 0, now = 0;
    const state = { calls: [], routes: {}, listeners: {}, clipboard: '', section: 'dictation', spoken: [], cancelled: 0, speechListeners: {}, audioRequests: [], audios: [], audioPlayed: [], objectUrls: new Map(), revoked: [] };
    state.session = { token: 'alice-token', username: isParent ? 'alice_parent' : 'alice',
        student: 'alice', isParent, generation: 1 };
    state.book = { id: bookId, title: '我的英语默写', grade: null, term: null, edition: '自建清单',
        lessons: [
            { id: 'default-list', title: '我的生词清单', number: 1, unit: '我的清单', custom: false },
            { id: 'custom-2', title: '重点句子', number: 2, unit: '我的清单', custom: true },
            { id: 'custom-3', title: '课外积累', number: 3, unit: '我的清单', custom: true },
        ] };
    state.books = requestedBooks ? clone(requestedBooks) : [state.book];
    state.book = state.books.find((book) => book.id === bookId) || state.book;
    state.wordlists = new Map();
    state.wordlistsByBook = new Map([[bookId, state.wordlists]]);
    state.wordlistsByStudent = new Map([['alice', state.wordlistsByBook]]);
    const listsFor = (student, selectedBook) => {
        if (!state.wordlistsByStudent.has(student)) state.wordlistsByStudent.set(student, new Map());
        const books = state.wordlistsByStudent.get(student);
        if (!books.has(selectedBook)) books.set(selectedBook, new Map());
        return books.get(selectedBook);
    };
    function wordlist(lesson, entries = [], base = 0, selectedBook = bookId) {
        return { book_id: selectedBook, lesson_id: lesson, words: entries.map((item) => typeof item === 'string' ? { text: item, spoken_text: item } : clone(item)),
            word_count: entries.length, revision: base, updated_at: base ? '2026-11-13T12:00:00+08:00' : null, updated_by: base ? 'alice' : null };
    }
    state.wordlists.set('default-list', wordlist('default-list', words, revision));
    state.wordlists.set('custom-2', wordlist('custom-2'));
    state.mistakes = mistakeStore;
    const mistakeKey = (student, selectedBook, lesson) => `${student}/${selectedBook}/${lesson}`;
    state.seedMistakes = (groups, student = 'alice') => {
        for (const group of groups) {
            const selectedBook = group.book_id || bookId;
            const entries = group.words.map((word) => ({ ...(typeof word === 'string' ? { text: word, spoken_text: word } : clone(word)),
                added_at: '2026-11-13T13:00:00+08:00', updated_at: '2026-11-13T13:00:00+08:00', updated_by: student }));
            state.mistakes.set(mistakeKey(student, selectedBook, group.lesson_id), { book_id: selectedBook, lesson_id: group.lesson_id, words: entries });
        }
    };
    state.seedMistakes(mistakes);
    state.mistakeGroups = (selectedBook = bookId, student = 'alice') => [...state.mistakes.entries()]
        .filter(([key, group]) => key.startsWith(student + '/') && group.book_id === selectedBook && group.words.length)
        .map(([, group]) => ({ ...clone(group), lesson: clone(state.books.find((item) => item.id === selectedBook)?.lessons.find((item) => item.id === group.lesson_id)), word_count: group.words.length }));
    state.voices = voices ?? [
        { name: 'Chinese default', lang: 'zh-CN', voiceURI: 'chinese', default: true },
        { name: 'English US', lang: 'en-US', voiceURI: 'english-us' },
        { name: 'English UK', lang: 'en-GB', voiceURI: 'english-uk' },
    ];

    class Element {
        constructor(tag = 'div', attributes = {}) {
            this.tagName = tag.toUpperCase(); this.attributes = { ...attributes }; this.children = []; this.parentElement = null;
            this.value = attributes.value || ''; this.hidden = Object.hasOwn(attributes, 'hidden'); this.disabled = Object.hasOwn(attributes, 'disabled');
            this.checked = Object.hasOwn(attributes, 'checked'); this.open = Object.hasOwn(attributes, 'open'); this.listeners = {}; this.ownText = '';
            this.dataset = new Proxy({}, { set: (target, name, value) => {
                target[name] = String(value); this.attributes['data-' + String(name).replace(/[A-Z]/g, (letter) => '-' + letter.toLowerCase())] = String(value); return true;
            } });
            this._classes = new Set((attributes.class || '').split(/\s+/).filter(Boolean));
            this.classList = { contains: (name) => this._classes.has(name),
                add: (...names) => { names.forEach((name) => this._classes.add(name)); this.syncClasses(); },
                remove: (...names) => { names.forEach((name) => this._classes.delete(name)); this.syncClasses(); },
                toggle: (name, enabled) => { enabled = enabled ?? !this._classes.has(name); if (enabled) this._classes.add(name); else this._classes.delete(name); this.syncClasses(); return enabled; } };
            for (const [name, value] of Object.entries(attributes)) if (name.startsWith('data-')) this.dataset[this.dataName(name)] = value;
            if (attributes.id) this.id = attributes.id;
        }
        dataName(name) { return name.slice(5).replace(/-([a-z])/g, (_, letter) => letter.toUpperCase()); }
        syncClasses() { this.attributes.class = [...this._classes].join(' '); }
        set className(value) { this._classes = new Set(String(value).split(/\s+/).filter(Boolean)); this.syncClasses(); }
        get className() { return this.attributes.class || ''; }
        set id(value) { this.attributes.id = String(value); elements.set(String(value), this); }
        get id() { return this.attributes.id || ''; }
        set type(value) { this.attributes.type = String(value); }
        get type() { return this.attributes.type || ''; }
        set maxLength(value) { this.attributes.maxlength = String(value); }
        get maxLength() { return Number(this.attributes.maxlength ?? -1); }
        set textContent(value) { this.ownText = String(value); this.children.forEach((child) => { child.parentElement = null; }); this.children = []; }
        get textContent() { return this.ownText + this.children.map((child) => child.textContent).join(''); }
        get innerText() { return this.textContent; }
        set innerHTML(_value) { throw new Error('Dictation content must use safe DOM nodes'); }
        get isContentEditable() { return this.getAttribute('contenteditable') === 'true' || this.parentElement?.isContentEditable || false; }
        get options() { return this.querySelectorAll('option'); }
        append(...children) { children.forEach((child) => this.appendChild(typeof child === 'string' ? Object.assign(new Element('text'), { textContent: child }) : child)); }
        appendChild(child) { child.parentElement?.removeChild(child); this.children.push(child); child.parentElement = this; return child; }
        removeChild(child) { const index = this.children.indexOf(child); if (index >= 0) this.children.splice(index, 1); child.parentElement = null; return child; }
        replaceChildren(...children) { this.children.forEach((child) => { child.parentElement = null; }); this.children = []; this.ownText = ''; this.append(...children); }
        remove() { this.parentElement?.removeChild(this); }
        setAttribute(name, value) { this.attributes[name] = String(value); if (name === 'id') this.id = value; if (name === 'class') this.className = value; if (name.startsWith('data-')) this.dataset[this.dataName(name)] = String(value); }
        getAttribute(name) { return this.attributes[name] ?? null; }
        removeAttribute(name) { delete this.attributes[name]; }
        matches(selector) {
            const attr = [...selector.matchAll(/\[([\w-]+)(?:=["']?([^\]"']+)["']?)?\]/g)];
            if (attr.some(([, name, value]) => !Object.hasOwn(this.attributes, name) || value !== undefined && this.attributes[name] !== value)) return false;
            let simple = selector.replace(/\[[^\]]+\]/g, '');
            if (simple.includes(':checked')) { if (!this.checked) return false; simple = simple.replace(':checked', ''); }
            const id = simple.match(/#([\w-]+)/)?.[1]; if (id && this.id !== id) return false;
            const classes = [...simple.matchAll(/\.([\w-]+)/g)].map((match) => match[1]); if (classes.some((name) => !this._classes.has(name))) return false;
            const tag = simple.match(/^[a-z][\w-]*/i)?.[0]; return !tag || this.tagName === tag.toUpperCase();
        }
        querySelectorAll(selector) { const queries = selector.split(',').map((value) => value.trim()); return this.children.flatMap((child) => [...(queries.some((query) => child.matches(query)) ? [child] : []), ...child.querySelectorAll(selector)]); }
        querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
        closest(selector) { return selector.split(',').some((query) => this.matches(query.trim())) ? this : this.parentElement?.closest(selector) || null; }
        contains(other) { return other === this || this.children.some((child) => child.contains(other)); }
        addEventListener(name, callback) { (this.listeners[name] ||= []).push(callback); }
        focus() { state.focused = this; document.activeElement = this; }
        scrollIntoView() {}
        select() { state.selected = this; }
        setSelectionRange() {}
        async fire(name, extra = {}) {
            let stopped = false;
            const event = { defaultPrevented: false, preventDefault() { this.defaultPrevented = true; }, stopPropagation() { stopped = true; }, target: this, ...extra };
            for (let node = this; node; node = node.parentElement) {
                event.currentTarget = node;
                for (const callback of node.listeners[name] || []) await callback(event);
                if (stopped) break;
            }
            if (!stopped) for (const callback of state.listeners[name] || []) await callback(event);
            await settle(); await settle();
            return event;
        }
    }

    const root = new Element('document'), stack = [root];
    const voidTags = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr']);
    for (const token of html.match(/<!--[\s\S]*?-->|<[^>]+>|[^<]+/g) || []) {
        if (token.startsWith('<!--') || token.startsWith('<!')) continue;
        if (token.startsWith('</')) { stack.pop(); continue; }
        if (token.startsWith('<')) {
            const tag = token.match(/^<([a-z0-9-]+)/i)?.[1].toLowerCase(); if (!tag) continue;
            const attributes = {};
            for (const match of token.slice(tag.length + 1, -1).matchAll(/([a-zA-Z_:][\w:.-]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g)) attributes[match[1]] = match[2] ?? match[3] ?? match[4] ?? '';
            const node = new Element(tag, attributes); stack.at(-1).appendChild(node);
            if (!voidTags.has(tag) && !token.endsWith('/>')) stack.push(node);
        } else stack.at(-1).ownText += token.replace(/\s+/g, ' ');
    }
    for (const select of root.querySelectorAll('select')) select.value = select.options.find((option) => option.getAttribute('selected') !== null)?.value || select.options[0]?.value || '';
    const field = (id) => { const node = elements.get(id); return node && root.contains(node) ? node : null; };
    assert.ok(field('english-dictation-panel'), 'The dictation panel must be integrated into the real subject page');
    field('main-page').classList.add('active');
    field('english-dictation-section').classList.add('active');
    field('login-page').classList.remove('active');
    field('english-dictation-panel').hidden = false;
    
    const document = { getElementById: field, createElement: (tag) => new Element(tag), createTextNode: (value) => Object.assign(new Element('text'), { textContent: value }),
        querySelectorAll: (query) => root.querySelectorAll(query), querySelector: (query) => root.querySelector(query),
        addEventListener(name, callback) { if (name === 'DOMContentLoaded') callback(); else (state.listeners[name] ||= []).push(callback); }, activeElement: null,
        body: root.querySelector('body'), hidden: false, visibilityState: 'visible' };

    state.capabilities = clone(capabilities);
    state.defaultReply = (call) => {
        if (call.url === prefix + '/audio/capabilities') {
            assert.equal(call.method, 'GET');
            return clone(state.capabilities);
        }
        if (call.url === prefix + '/audio/prepare') {
            assert.equal(call.method, 'POST');
            assert.ok(Array.isArray(call.body.texts));
            assert.ok(call.body.texts.length <= 400, 'Audio prewarming respects the subject batch limit');
            assert.equal(new Set(call.body.texts).size, call.body.texts.length, 'Prewarming sends distinct spoken text');
            return { enabled: true, accepted: call.body.texts.length, cached: 0, pending: call.body.texts.length, rejected: 0 };
        }
        if (call.url === prefix + '/books') return { items: clone(state.books), count: state.books.length };
        if (call.url === prefix + '/lessons' && call.method === 'POST') {
            const target = state.books.find((book) => book.id === call.body.book_id);
            assert.ok(target, 'Unknown target book');
            const lesson = { id: 'custom-' + (target.lessons.length + 1), title: call.body.title, number: call.body.number ?? null, custom: true, unit: '我的其他清单' };
            target.lessons.push(lesson);
            return { lesson: clone(lesson), duplicate: false };
        }
        const query = call.url.match(new RegExp(`^${prefix}/(lessons|wordlists|mistakes)\\?book_id=([^&]+)$`));
        if (query) {
            const selectedBook = decodeURIComponent(query[2]), book = state.books.find((item) => item.id === selectedBook);
            assert.ok(book, 'Unknown book: ' + selectedBook);
            const lists = listsFor(call.student, selectedBook);
            if (query[1] === 'lessons') { const items = call.student === 'alice' ? book.lessons : book.lessons.filter((lesson) => !lesson.custom); return { items: clone(items), count: items.length }; }
            if (query[1] === 'wordlists') return { items: [...lists.values()].map(clone), count: lists.size };
            const items = state.mistakeGroups(selectedBook, call.student);
            return { items, count: items.length, word_count: items.reduce((total, group) => total + group.words.length, 0) };
        }
        if (call.url === prefix + '/mistakes' && call.method === 'POST') {
            let added = 0, existing = 0;
            for (const item of call.body.items) {
                const key = mistakeKey(call.student, item.book_id, item.lesson_id);
                const group = state.mistakes.get(key) || { book_id: item.book_id, lesson_id: item.lesson_id, words: [] };
                for (const word of item.words) {
                    const previous = group.words.find((saved) => saved.text === word.text);
                    if (previous) { if (!call.body.preserve_existing) { previous.spoken_text = word.spoken_text || word.text; previous.updated_by = call.username; } existing += 1; continue; }
                    group.words.push({ ...clone(word), spoken_text: word.spoken_text || word.text, added_at: '2026-11-13T13:00:00+08:00', updated_at: '2026-11-13T13:00:00+08:00', updated_by: call.username });
                    added += 1;
                }
                state.mistakes.set(key, group);
            }
            return { added_count: added, existing_count: existing };
        }
        const deletion = call.url.match(new RegExp(`^${prefix}/mistakes/([^/?]+)/([^/?]+)$`));
        if (deletion && call.method === 'DELETE') {
            const key = mistakeKey(call.student, decodeURIComponent(deletion[1]), decodeURIComponent(deletion[2]));
            const group = state.mistakes.get(key);
            const before = group?.words.length || 0;
            if (group) group.words = group.words.filter((word) => !call.body.words.includes(word.text));
            return { removed_count: before - (group?.words.length || 0) };
        }
        const match = call.url.match(new RegExp(`^${prefix}/wordlists/([^/?]+)/([^/?]+)$`));
        assert.ok(match, 'Unexpected dictation request: ' + call.url);
        const selectedBook = decodeURIComponent(match[1]), lesson = decodeURIComponent(match[2]);
        const lists = listsFor(call.student, selectedBook);
        const current = lists.get(lesson) || wordlist(lesson, [], 0, selectedBook);
        if (call.method === 'GET') return { wordlist: clone(current), lesson: clone(state.books.find((item) => item.id === selectedBook)?.lessons.find((item) => item.id === lesson)) };
        assert.equal(call.method, 'PUT');
        assert.equal(call.body.base_revision, current.revision, 'Saves must use the current server revision');
        const entries = call.body.words.filter((word, index, list) => list.findIndex((other) => other.text === word.text) === index);
        const saved = wordlist(lesson, entries, current.revision + 1, selectedBook);
        lists.set(lesson, saved);
        return { wordlist: clone(saved), duplicates_removed: call.body.words.length - entries.length };
    };
    const speechSynthesis = {
        speaking: false, pending: false, paused: false,
        getVoices: () => [...state.voices],
        addEventListener(name, callback) { (state.speechListeners[name] ||= []).push(callback); },
        removeEventListener(name, callback) { state.speechListeners[name] = (state.speechListeners[name] || []).filter((item) => item !== callback); },
        speak(utterance) { state.spoken.push(utterance); state.currentUtterance = utterance; this.speaking = true; utterance.emit('start', { utterance }); },
        cancel() { state.cancelled += 1; this.speaking = false; this.pending = false; state.currentUtterance = null; },
        resume() { this.paused = false; },
    };
    class SpeechSynthesisUtterance {
        constructor(text) { this.text = text; this.listeners = {}; }
        addEventListener(name, callback) { (this.listeners[name] ||= []).push(callback); }
        removeEventListener(name, callback) { this.listeners[name] = (this.listeners[name] || []).filter((item) => item !== callback); }
        emit(name, event = {}) { this[`on${name}`]?.(event); for (const callback of this.listeners[name] || []) callback(event); }
    }
    class FakeAudio extends Element {
        constructor() { super('audio'); this.src = ''; this.currentTime = 0; this.playbackRate = 1; this.defaultPlaybackRate = 1; this.paused = true; this.readyState = 4; state.audios.push(this); }
        get currentSrc() { return this.src; }
        play() {
            if (state.audioPlayError) return Promise.reject(state.audioPlayError);
            this.paused = false; state.currentAudio = this;
            state.audioPlayed.push({ audio: this, src: this.src, playbackRate: this.playbackRate, currentTime: this.currentTime });
            this.emit('play');
            return state.audioPlay ? state.audioPlay(this) : Promise.resolve();
        }
        pause() { this.paused = true; this.pauseCount = (this.pauseCount || 0) + 1; if (state.currentAudio === this) state.currentAudio = null; }
        load() { this.loadCount = (this.loadCount || 0) + 1; }
        emit(name, event = {}) { this['on' + name]?.({ target: this, ...event }); for (const callback of this.listeners[name] || []) callback({ target: this, ...event }); }
        removeAttribute(name) { super.removeAttribute(name); if (name === 'src') this.src = ''; }
    }
    class ObjectURL extends URL {
        static createObjectURL(blob) { assert.ok(blob instanceof Blob); const value = 'blob:english-dictation-' + (state.objectUrls.size + state.revoked.length + 1); state.objectUrls.set(value, blob); return value; }
        static revokeObjectURL(value) { state.revoked.push(value); state.objectUrls.delete(value); }
    }
    function audioResponse(status = 200, { type = 'audio/wav', blob = new Blob(['RIFF0123WAVEdata'], { type }) } = {}) {
        return { status, ok: status >= 200 && status < 300, headers: { get: (name) => name.toLowerCase() === 'content-type' ? type : null },
            blob: async () => blob, json: async () => ({ error: 'Server audio unavailable' }) };
    }
    state.audioResponse = audioResponse;
    const fetchAudio = async (url, options = {}) => {
        assert.equal(url, '/api/subjects/english/dictation/audio', 'Only the dedicated English speech endpoint should be fetched directly');
        const call = { url, method: options.method || 'GET', headers: options.headers || {}, body: options.body ? JSON.parse(options.body) : null, signal: options.signal, credentials: options.credentials };
        state.audioRequests.push(call);
        return state.audioFetch ? state.audioFetch(call) : audioResponse(state.audioStatus || 200);
    };
    const window = { Audio: FakeAudio, speechSynthesis, SpeechSynthesisUtterance, addEventListener(name, callback) { (state.listeners[name] ||= []).push(callback); } };
    window.englishDictationHost = {
        getSession: () => clone(state.session), stopOtherSpeech() { state.otherSpeechStops = (state.otherSpeechStops || 0) + 1; },
        async apiRequest(url, options = {}) {
            url = url.replace(/^\/api/, '');
            const call = { url, method: options.method || 'GET', body: typeof options.body === 'string' ? JSON.parse(options.body) : clone(options.body), signal: options.signal, username: state.session.username,
                student: state.session.student };
            state.calls.push(call);
            return clone(state.routes[url] ? await state.routes[url](call) : state.defaultReply(call));
        },
    };
    const context = vm.createContext({ window, document, speechSynthesis, SpeechSynthesisUtterance, Element, HTMLElement: Element,
        localStorage: { getItem: (key) => storage.get(key) ?? null, setItem: (key, value) => storage.set(key, String(value)), removeItem: (key) => storage.delete(key) },
        navigator: { clipboard: { writeText: async (value) => { state.clipboard = value; } } },
        URL: ObjectURL, URLSearchParams, Blob, AbortController, fetch: fetchAudio, Audio: FakeAudio, structuredClone, console, queueMicrotask,
        Date: class extends Date { static now() { return now; } },
        setTimeout(callback, delay = 0, ...args) { const id = ++timerId; timers.set(id, { at: now + Number(delay), callback: () => callback(...args) }); return id; },
        clearTimeout(id) { timers.delete(id); }, requestAnimationFrame: (callback) => callback(),
    });
    vm.runInContext(source, context);
    return { state, storage, context, field, root, document, api: window.englishDictation, speechSynthesis, Element,
        async flush() { await settle(); await settle(); },
        async tick(milliseconds) {
            const target = now + milliseconds;
            for (let count = 0; count < 1000; count += 1) {
                const next = [...timers].filter(([, timer]) => timer.at <= target).sort((a, b) => a[1].at - b[1].at || a[0] - b[0])[0];
                if (!next) { now = target; await settle(); await settle(); return; }
                now = next[1].at; timers.delete(next[0]); next[1].callback(); await settle(); await settle();
            }
            throw new Error('Fake timer loop did not settle');
        },
        async type(id, value, event = 'input') { const node = field(id); assert.ok(node, 'Missing field: ' + id); node.value = value; await node.fire(event); },
        async chooseLesson(number = 1) {
            const item = state.books[0].lessons[number - 1];
            const button = field('english-dictation-lessons').querySelectorAll('button').find((button) => button.dataset.lessonId === item?.id);
            assert.ok(button, `Missing lesson ${number}`); await button.fire('click');
        },
        async openLesson(number = 1) { await window.englishDictation.open(); await this.chooseLesson(number); },
        async chooseList(id) {
            const button = field('english-dictation-lessons').querySelectorAll('button').find((button) => button.dataset.lessonId === id);
            assert.ok(button, 'Missing list ' + id);
            const group = button.closest('details');
            if (group && !group.open) { group.open = true; await group.fire('toggle'); }
            await button.fire('click');
        },
        async chooseBook(id) { const select = field('english-dictation-book'); select.value = id; await select.fire('change'); },
        async start() { await field('english-dictation-start').fire('click'); },
        async finishRun(count) {
            await field('english-dictation-play').fire('click');
            for (let index = 0; index < count; index += 1) {
                await this.finishSpeech();
                await field('english-dictation-next').fire('click');
            }
            assert.equal(field('english-dictation-finish').hidden, false);
        },
        async openMistakes() { await field('english-dictation-mode-mistakes').fire('click'); },
        async chooseMistakeLessons(ids) {
            for (const input of field('english-dictation-mistakes-groups').querySelectorAll('input')) {
                input.checked = ids.includes(input.value); await input.fire('change');
            }
        },
        async markReviewWords(words) {
            const labels = field('english-dictation-review-list').querySelectorAll('label');
            for (const label of labels) {
                const input = label.querySelector('input');
                input.checked = words.some((word) => label.textContent.includes(word)); await input.fire('change');
            }
        },
        async finishAudio() { const audio = state.currentAudio; assert.ok(audio, 'No audio to finish'); state.currentAudio = null; audio.paused = true; audio.emit('ended'); await settle(); await settle(); return audio; },
        async finishItem() { for (let count = 0; count < Number(field('english-dictation-repetitions').value || 2); count += 1) { if (state.currentAudio) await this.finishAudio(); else await this.finishSpeech(); if (count + 1 < Number(field('english-dictation-repetitions').value || 2)) await this.tick(700); } },
        async finishSpeech() { const utterance = state.currentUtterance; assert.ok(utterance, 'No speech to finish'); speechSynthesis.speaking = false; state.currentUtterance = null; utterance.emit('end', { utterance }); await settle(); await settle(); return utterance; },
        async failSpeech(error = 'synthesis-failed') { const utterance = state.currentUtterance; assert.ok(utterance, 'No speech to fail'); speechSynthesis.speaking = false; state.currentUtterance = null; utterance.emit('error', { error, utterance }); await settle(); await settle(); return utterance; },
        async voicesChanged(next) { state.voices = next; for (const callback of state.speechListeners.voiceschanged || []) callback(); speechSynthesis.onvoiceschanged?.(); await settle(); await settle(); },
        async space(target = document.body, extra = {}) { return target.fire('keydown', { key: ' ', code: 'Space', keyCode: 32, repeat: false, ...extra }); },
        async nativeSpace(target, extra = {}) {
            const event = await this.space(target, extra);
            await target.fire('keyup', { key: ' ', code: 'Space', keyCode: 32, ...extra });
            if (!event.defaultPrevented && !extra.repeat && !target.disabled && target.tagName === 'BUTTON') await target.fire('click');
            return event;
        },
        visibleText(node = field('english-dictation-panel')) {
            if (node.hidden || node.getAttribute('aria-hidden') === 'true') return '';
            return [node.ownText, node.value, node.getAttribute('aria-label') || '', node.getAttribute('title') || '', ...node.children.map((child) => this.visibleText(child))].join(' ');
        },
    };
}


test('English defaults open a saved list with an authenticated audio-first player', async () => {
    const ui = englishDictationUI();
    await ui.api.open();
    assert.equal(ui.field('english-dictation-words').value, 'apple\nWhere is my schoolbag?');
    await ui.start();
    assert.equal(ui.state.audioRequests.length, 0);
    await ui.space();
    assert.equal(ui.state.audioRequests.length, 1);
    assert.equal(ui.state.audioRequests[0].headers.Authorization, 'Bearer alice-token');
    assert.deepEqual(ui.state.audioRequests[0].body, { text: 'apple' });
    assert.equal(ui.state.audioPlayed.length, 1);
    assert.equal(ui.state.spoken.length, 0);
});

async function finishRound(ui, count) {
    await ui.field('english-dictation-play').fire('click');
    for (let index = 0; index < count; index += 1) {
        await ui.finishItem();
        await ui.field('english-dictation-next').fire('click');
    }
    assert.equal(ui.field('english-dictation-finish').hidden, false);
}

test('one line remains one case-sensitive word, phrase or punctuated sentence and the 500-character boundary is not truncated', async () => {
    const ui = englishDictationUI();
    await ui.api.open();
    const long = "Let's " + 'a'.repeat(494);
    assert.equal(long.length, 500);
    const expected = ['I', 'i', "Let's play, Tom.", 'Where is my schoolbag?', 'look after', 'one | two', 'Tom’s book.', long];
    await ui.type('english-dictation-words', [...expected, "Let's play, Tom."].join('\n'));
    await ui.field('english-dictation-save').fire('click');
    const save = ui.state.calls.find((call) => call.method === 'PUT');
    assert.deepEqual(save.body.words.map((word) => word.text), expected);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), expected);
    const saves = ui.state.calls.filter((call) => call.method === 'PUT').length;
    await ui.type('english-dictation-words', long + 'x');
    await ui.field('english-dictation-save').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, saves);
    assert.equal(ui.field('english-dictation-words').value.length, 501);
    assert.match(ui.field('english-dictation-message').textContent, /500/);
    const merged = Array.from({ length: 400 }, (_, index) => '😀'.repeat(490) + String(index).padStart(10, '0'));
    const mergedRaw = merged.join('\n');
    assert.ok(mergedRaw.length > 120000);
    assert.ok(ui.field('english-dictation-words').maxLength >= mergedRaw.length, 'The input field must accept the combined lists without browser truncation');
    await ui.type('english-dictation-words', mergedRaw);
    await ui.field('english-dictation-save').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, saves + 1);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), merged);
    await ui.type('english-dictation-words', Array.from({ length: 401 }, (_, index) => 'entry ' + index).join('\n'));
    await ui.field('english-dictation-save').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, saves + 1);
    assert.match(ui.field('english-dictation-message').textContent, /400/);
});

test('linked parents can create lists and prepare child-scoped words without initializing learning or exams', async () => {
    const ui = englishDictationUI({ isParent: true }); ui.state.session.token = 'parent-token';
    await ui.api.open();
    assert.equal(ui.field('english-dictation-words').disabled, false);
    await ui.type('english-dictation-custom-title', 'Unit 2 sentences');
    await ui.type('english-dictation-custom-number', '4');
    await ui.field('english-dictation-add-lesson').fire('click');
    await ui.type('english-dictation-words', "I'm ready.\nLet's go!");
    await ui.field('english-dictation-save').fire('click');
    const creation = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/lessons');
    assert.deepEqual(creation.body, { book_id: bookId, title: 'Unit 2 sentences', number: 4 });
    const saved = ui.state.calls.find((call) => call.method === 'PUT');
    assert.equal(saved.username, 'alice_parent'); assert.equal(saved.student, 'alice');
    assert.deepEqual(saved.body.words.map((word) => word.text), ["I'm ready.", "Let's go!"]);
    assert.ok(ui.state.calls.every((call) => call.url.startsWith(prefix + '/')));
    await ui.start(); await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.state.audioRequests[0].headers.Authorization, 'Bearer parent-token');
    assert.ok(ui.state.otherSpeechStops > 0);
});

test('first Space reads the current item twice at normal speed, waits while busy and releases its object URL', async () => {
    const ui = englishDictationUI(); await ui.api.open(); await ui.start();
    assert.doesNotMatch(ui.visibleText(), /apple|Where is my schoolbag/);
    await ui.space();
    const audio = ui.state.currentAudio;
    assert.equal(ui.state.audioPlayed.length, 1); assert.equal(ui.state.audioPlayed[0].playbackRate, 1);
    assert.match(ui.field('english-dictation-position').textContent, /1/);
    await ui.space(); await ui.field('english-dictation-next').fire('click');
    assert.equal(ui.state.audioRequests.length, 1);
    await ui.finishAudio(); await ui.tick(699);
    assert.equal(ui.state.audioPlayed.length, 1);
    await ui.space(); await ui.tick(1);
    assert.equal(ui.state.audioPlayed.length, 2); assert.equal(ui.state.currentAudio, audio);
    assert.equal(ui.state.audioRequests.length, 1, 'Repeat the fetched recording rather than issuing the text again');
    await ui.finishAudio(); await ui.tick(1000);
    assert.equal(ui.state.audioPlayed.length, 2, 'Finishing an item must wait for the learner');
    assert.equal(ui.state.objectUrls.size, 0); assert.equal(ui.state.revoked.length, 1);
    await ui.space();
    assert.equal(ui.state.audioRequests.length, 2);
    assert.deepEqual(ui.state.audioRequests[1].body, { text: 'Where is my schoolbag?' });
});

test('native button Space advances once and typing, IME and held or modified shortcuts are not consumed', async () => {
    const ui = englishDictationUI(); await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.start();
    await ui.nativeSpace(ui.field('english-dictation-play'));
    assert.equal(ui.state.audioPlayed.length, 1);
    await ui.finishAudio();
    await ui.space(ui.document.body, { repeat: true });
    assert.equal(ui.state.audioPlayed.length, 1);
    await ui.nativeSpace(ui.field('english-dictation-next'));
    assert.equal(ui.state.audioPlayed.length, 2);
    for (const tag of ['input', 'textarea', 'select']) {
        const input = new ui.Element(tag); ui.field('english-dictation-player').appendChild(input);
        assert.equal((await ui.space(input)).defaultPrevented, false, tag);
    }
    const editor = new ui.Element('div', { contenteditable: 'true' }); const child = new ui.Element('span'); editor.appendChild(child); ui.field('english-dictation-player').appendChild(editor);
    assert.equal((await ui.space(child)).defaultPrevented, false);
    for (const extra of [{ isComposing: true }, { keyCode: 229 }, { ctrlKey: true }, { altKey: true }, { metaKey: true }, { shiftKey: true }]) {
        assert.equal((await ui.space(ui.document.body, extra)).defaultPrevented, false, JSON.stringify(extra));
    }
    assert.equal(ui.state.audioPlayed.length, 2);
    ui.field('english-dictation-section').classList.remove('active');
    assert.equal((await ui.space()).defaultPrevented, false);
});

test('server audio works without browser voices and only a failed server falls back to an English device voice', async () => {
    const server = englishDictationUI({ voices: [] }); await server.api.open(); await server.start(); await server.field('english-dictation-play').fire('click');
    assert.equal(server.state.audioPlayed.length, 1); assert.equal(server.state.spoken.length, 0);
    const fallback = englishDictationUI({ voices: [
        { name: 'Albert', lang: 'en-US', voiceURI: 'albert', default: true, localService: true },
        { name: 'Samantha', lang: 'en-US', voiceURI: 'samantha', localService: true },
        { name: 'Mandarin default', lang: 'zh-CN', voiceURI: 'zh', default: true },
    ] }); fallback.state.audioStatus = 503;
    await fallback.api.open(); await fallback.start(); await fallback.field('english-dictation-play').fire('click');
    assert.equal(fallback.state.audioRequests.length, 1); assert.equal(fallback.state.audioPlayed.length, 0);
    assert.equal(fallback.state.spoken.length, 1);
    assert.equal(fallback.state.spoken[0].text, 'apple'); assert.equal(fallback.state.spoken[0].rate, 1);
    assert.equal(fallback.state.spoken[0].voice.name, 'Samantha', 'Default fallback should prefer a natural voice over a novelty voice');
    assert.match(fallback.state.spoken[0].voice.lang, /^en(?:-|$)/i);
    await fallback.finishSpeech(); await fallback.tick(700); await fallback.finishSpeech();
    assert.equal(fallback.state.spoken.length, 2);
    const none = englishDictationUI({ voices: [{ name: 'Chinese default', lang: 'zh-CN', default: true }] }); none.state.audioStatus = 503;
    await none.api.open(); await none.start(); await none.field('english-dictation-play').fire('click');
    assert.equal(none.state.spoken.length, 0);
    assert.match(none.field('english-dictation-message').textContent, /English|英语/);
    await none.voicesChanged([{ name: 'British English', lang: 'en-GB', voiceURI: 'gb' }]);
    await none.field('english-dictation-play').fire('click');
    assert.equal(none.state.spoken[0].voice.lang, 'en-GB');
});

test('bad WAV responses fall back, whereas expired authentication cannot play through a device fallback', async () => {
    for (const options of [{ type: 'application/json' }, { blob: new Blob([], { type: 'audio/wav' }) }]) {
        const ui = englishDictationUI(); ui.state.audioFetch = () => ui.state.audioResponse(200, options);
        await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
        assert.equal(ui.state.audioPlayed.length, 0); assert.equal(ui.state.spoken.length, 1);
    }
    const auth = englishDictationUI(); auth.state.audioStatus = 401;
    await auth.api.open(); await auth.start(); await auth.field('english-dictation-play').fire('click');
    assert.equal(auth.state.audioPlayed.length, 0); assert.equal(auth.state.spoken.length, 0);
    assert.match(auth.field('english-dictation-message').textContent, /登录/);
    assert.equal(auth.field('english-dictation-next').disabled, true);
    auth.state.audioStatus = 200; await auth.field('english-dictation-play').fire('click');
    assert.deepEqual(auth.state.audioRequests.at(-1).body, { text: 'apple' });
    assert.match(auth.field('english-dictation-position').textContent, /1/);
});

test('leaving aborts a pending audio request and a late successful response cannot start playback', async () => {
    const ui = englishDictationUI(); const gate = deferred(); ui.state.audioFetch = () => gate.promise;
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    const pending = ui.state.audioRequests[0];
    ui.api.leaveView();
    assert.equal(pending.signal.aborted, true);
    gate.resolve(ui.state.audioResponse()); await ui.flush();
    assert.equal(ui.state.audioPlayed.length, 0); assert.equal(ui.state.spoken.length, 0);
    assert.equal(ui.state.objectUrls.size, 0);
    ui.state.audioFetch = null; await ui.api.open(); await ui.field('english-dictation-resume').fire('click');
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'apple' });
    const interrupted = ui.state.currentAudio; const endedBeforeOpen = interrupted.onended;
    await ui.api.open();
    assert.equal(ui.field('english-dictation-home').hidden, false);
    assert.equal(ui.field('english-dictation-player').hidden, true);
    assert.ok(interrupted.pauseCount > 0, 'Reopening the module must stop its active recording');
    const beforeResume = ui.state.audioPlayed.length;
    endedBeforeOpen(); await ui.tick(1000);
    assert.equal(ui.state.audioPlayed.length, beforeResume);
    await ui.field('english-dictation-resume').fire('click'); await ui.field('english-dictation-play').fire('click');
    const ended = ui.state.currentAudio.onended; const beforeReset = ui.state.audioPlayed.length;
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    ended(); await ui.tick(1000);
    assert.equal(ui.state.audioPlayed.length, beforeReset);
    assert.equal(ui.state.objectUrls.size, 0);
    assert.equal(ui.field('english-dictation-review-list').children.length, 0);
});

test('late audio blob and rejected play promises cannot revive speech after reset or navigation', async () => {
    const blobGate = deferred(); const ui = englishDictationUI();
    ui.state.audioFetch = () => ({ ...ui.state.audioResponse(), blob: () => blobGate.promise });
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    ui.api.reset(); blobGate.resolve(new Blob(['RIFF-new-WAVE'], { type: 'audio/wav' })); await ui.flush();
    assert.equal(ui.state.audios.length, 0); assert.equal(ui.state.spoken.length, 0);
    const playing = deferred(); const second = englishDictationUI(); second.state.audioPlay = () => playing.promise;
    await second.api.open(); await second.start(); await second.field('english-dictation-play').fire('click');
    const audio = second.state.currentAudio;
    const oldError = audio.onerror;
    second.api.leaveView(); playing.reject(new Error('Late playback failure')); oldError(); await second.flush();
    assert.equal(second.state.spoken.length, 0);
    assert.equal(second.state.objectUrls.size, 0);
    assert.ok(audio.pauseCount > 0);
});

test('only a fully heard item can be manually marked and saved as a mistake', async () => {
    const ui = englishDictationUI(); await ui.api.open(); await ui.start();
    await ui.field('english-dictation-play').fire('click'); await ui.finishItem();
    await ui.field('english-dictation-next').fire('click'); await ui.finishAudio();
    await ui.field('english-dictation-player-exit').fire('click'); await ui.field('english-dictation-end-run').fire('click');
    const labels = ui.field('english-dictation-review-list').querySelectorAll('label');
    assert.equal(labels[0].querySelector('input').disabled, false);
    assert.equal(labels[1].querySelector('input').disabled, true);
    for (const label of labels) { const box = label.querySelector('input'); box.checked = true; await box.fire('change'); }
    await ui.field('english-dictation-save-mistakes').fire('click');
    const saved = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.deepEqual(saved.body.items.map((item) => item.words.map((word) => word.text)), [['apple']]);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), ['apple', 'Where is my schoolbag?']);
    assert.equal(ui.state.calls.some((call) => call.body && Object.hasOwn(call.body, 'score')), false);
});

test('multi-list mistake review reads exact duplicates once, saves every source and removes mistakes without editing the original lists', async () => {
    const ui = englishDictationUI({ mistakes: [
        { lesson_id: 'default-list', words: ['apple', "Let's go!"] },
        { lesson_id: 'custom-2', words: ['apple', 'Apple'] },
    ] });
    ui.state.wordlists.set('custom-2', { book_id: bookId, lesson_id: 'custom-2', words: ['apple', 'Apple'].map((text) => ({ text, spoken_text: text })), word_count: 2, revision: 1 });
    await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.openMistakes();
    await ui.chooseMistakeLessons(['default-list', 'custom-2']); await ui.field('english-dictation-mistakes-start').fire('click');
    await finishRound(ui, 3);
    assert.deepEqual(ui.state.audioRequests.map((call) => call.body.text), ['apple', "Let's go!", 'Apple']);
    await ui.markReviewWords(['apple', "Let's go!", 'Apple']); await ui.field('english-dictation-save-mistakes').fire('click');
    const saved = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.equal(saved.body.items.length, 2);
    assert.deepEqual(saved.body.items.map((item) => [item.lesson_id, item.words.map((word) => word.text)]), [
        ['default-list', ['apple', "Let's go!"]], ['custom-2', ['apple', 'Apple']],
    ]);
    await ui.field('english-dictation-finish-back').fire('click'); await ui.openMistakes();
    const remove = ui.field('english-dictation-mistakes-groups').querySelectorAll('button').find((button) => button.getAttribute('aria-label')?.includes('我的生词清单') && button.getAttribute('aria-label')?.endsWith('移除 apple'));
    assert.ok(remove); await remove.fire('click');
    assert.deepEqual(ui.state.mistakeGroups()[0].words.map((word) => word.text), ["Let's go!"]);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), ['apple', 'Where is my schoolbag?']);
    assert.deepEqual(ui.state.wordlists.get('custom-2').words.map((word) => word.text), ['apple', 'Apple']);
});

test('mistake saving retains checked choices after an unknown delivery and retries without duplicate entries', async () => {
    const ui = englishDictationUI({ words: ['apple'] }); await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.start();
    await finishRound(ui, 1); await ui.markReviewWords(['apple']);
    let failed = false;
    ui.state.routes[prefix + '/mistakes'] = (call) => {
        const result = ui.state.defaultReply(call);
        if (!failed) { failed = true; throw new Error('保存回执丢失'); }
        return result;
    };
    await ui.field('english-dictation-save-mistakes').fire('click');
    assert.match(ui.field('english-dictation-save-mistakes').textContent, /重试/);
    assert.equal(ui.field('english-dictation-review-list').querySelector('input').checked, true);
    await ui.field('english-dictation-save-mistakes').fire('click');
    assert.equal(ui.state.mistakeGroups()[0].words.length, 1);
    assert.equal(ui.field('english-dictation-save-mistakes').disabled, true);
});

test('a list revision conflict keeps raw local lines until the explicit two-click cloud choice', async () => {
    const storage = new Map(); const ui = englishDictationUI({ storage }); await ui.api.open();
    const local = "Let's keep this, please.\none | two\nI";
    ui.state.routes[wordPath()] = (call) => {
        if (call.method === 'PUT') throw Object.assign(new Error('新版冲突'), { status: 409 });
        return ui.state.defaultReply(call);
    };
    await ui.type('english-dictation-words', local); await ui.field('english-dictation-save').fire('click');
    assert.equal(ui.field('english-dictation-conflict').hidden, false);
    assert.equal(ui.field('english-dictation-words').value, local);
    await ui.field('english-dictation-copy-local').fire('click'); assert.equal(ui.state.clipboard, local);
    ui.state.wordlists.get('default-list').words = [{ text: 'Cloud sentence.', spoken_text: 'Cloud sentence.' }]; ui.state.wordlists.get('default-list').revision = 3;
    await ui.field('english-dictation-load-cloud').fire('click');
    assert.equal(ui.field('english-dictation-words').value, local);
    await ui.field('english-dictation-keep-cloud').fire('click'); assert.equal(storage.size, 1);
    ui.state.wordlists.get('default-list').words = [{ text: 'Newest cloud sentence.', spoken_text: 'Newest cloud sentence.' }]; ui.state.wordlists.get('default-list').revision = 4;
    await ui.field('english-dictation-confirm-cloud').fire('click');
    assert.equal(ui.field('english-dictation-words').value, 'Newest cloud sentence.'); assert.equal(storage.size, 0);
});

test('account reset aborts pending list loads and cannot expose the previous learner when a late response arrives', async () => {
    const ui = englishDictationUI({ words: ['Alice private phrase.'] }); const gate = deferred(); let original;
    ui.state.routes[wordPath()] = (call) => { original = call; return gate.promise; };
    const opening = ui.api.open(); await ui.flush();
    assert.ok(original);
    const aliceCloud = ui.state.defaultReply(original);
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    delete ui.state.routes[wordPath()]; await ui.api.open();
    gate.resolve(aliceCloud); await opening; await ui.flush();
    assert.equal(original.signal.aborted, true);
    assert.equal(ui.field('english-dictation-words').value, '');
    assert.doesNotMatch(ui.field('english-dictation-panel').textContent, /Alice private phrase/);
    assert.equal(ui.state.audioPlayed.length, 0);

    const leaving = englishDictationUI(); await leaving.api.open();
    const saveGate = deferred(); let saving;
    leaving.state.routes[wordPath()] = (call) => {
        if (call.method === 'PUT') { saving = call; return saveGate.promise; }
        return leaving.state.defaultReply(call);
    };
    await leaving.type('english-dictation-words', 'A new sentence before leaving.');
    const starting = leaving.start(); await leaving.flush();
    assert.ok(saving);
    leaving.api.leaveView();
    assert.equal(saving.signal.aborted, true);
    saveGate.resolve(leaving.state.defaultReply(saving)); await starting; await leaving.flush();
    assert.equal(leaving.field('english-dictation-player').hidden, true, 'A late save may not force the departed learner into the player');
    assert.equal(leaving.state.audioPlayed.length, 0);
});

test('a full 500-character sentence reaches the authenticated speech request unchanged', async () => {
    const text = "Let's " + 'a'.repeat(481) + ', I am ready!';
    assert.equal(text.length, 500);
    const ui = englishDictationUI({ words: [text] }); await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.state.audioRequests[0].body.text, text);
    assert.equal(ui.state.audioRequests[0].body.text.length, 500);
    assert.equal(ui.state.audioPlayed[0].playbackRate, 1);
});

const textbookId = 'shanghai-english-grade4-term1-2026';
function englishBooks() {
    const topics = ['My school', 'My classmates', 'Animals and their homes', 'Our birthday', 'Visiting places', "It's autumn!", 'My healthy breakfast', 'Be honest', 'What time is it?', 'Weather'];
    const textbook = { id: textbookId, title: '四年级上册英语 · 2026新版', edition: '2026新版五四学制', grade: 4, term: 1,
        lessons: topics.map((topic, index) => ({
            id: `unit-${String(index + 1).padStart(2, '0')}`, title: '默写内容', unit: `Unit ${index + 1} · ${topic}`, number: null, custom: false,
        })) };
    return [textbook, { id: bookId, title: '我的英语默写', edition: '自建清单', lessons: [
        { id: 'default-list', title: '我的单词与句子', number: null, unit: '我的清单', custom: false },
    ] }];
}
function textbookList(id, words = [], revision = 0) {
    return { book_id: textbookId, lesson_id: id, words: words.map((text) => ({ text, spoken_text: text })),
        word_count: words.length, revision, updated_at: revision ? '2026-11-14T19:00:00+08:00' : null };
}

test('the first textbook folder has ten directly selectable units and no automatic selection, while the legacy folder keeps its default list', async () => {
    const ui = englishDictationUI({ books: englishBooks() });
    await ui.api.open();
    assert.deepEqual(ui.field('english-dictation-book').options.map((option) => option.value), [textbookId, bookId]);
    assert.equal(ui.field('english-dictation-book').value, textbookId);
    const directory = ui.field('english-dictation-lessons');
    assert.equal(directory.querySelectorAll('details').length, 0, 'A unit is a direct entry, without a second list level');
    assert.deepEqual(directory.querySelectorAll('button').map((button) => button.dataset.lessonId), Array.from({ length: 10 }, (_, index) => 'unit-' + String(index + 1).padStart(2, '0')));
    assert.equal(ui.field('english-dictation-editor').hidden, true);
    assert.equal(ui.field('english-dictation-select-prompt').hidden, false);
    assert.equal(ui.state.calls.some((call) => call.url.startsWith(prefix + '/wordlists/' + textbookId + '/')), false);
    assert.equal(ui.state.audioRequests.length, 0);
    await ui.chooseBook(bookId);
    assert.equal(ui.field('english-dictation-editor').hidden, false);
    assert.equal(ui.field('english-dictation-words').value, 'apple\nWhere is my schoolbag?');
});

test('one unit accepts words and sentences together and neighboring unit content stays independent', async () => {
    const ui = englishDictationUI({ books: englishBooks() });
    await ui.api.open(); await ui.chooseList('unit-01');
    const first = ui.field('english-dictation-lessons').querySelectorAll('button').find((button) => button.dataset.lessonId === 'unit-01');
    assert.match(first.textContent, /Unit 1.*My school/);
    assert.doesNotMatch(first.textContent, /单词与短语|默写内容/);
    assert.equal(ui.field('english-dictation-lesson-title').textContent, 'Unit 1 · My school');
    const wordsAndSentences = ['classroom', 'library', 'Where is my classroom?', "Let's meet in the library, Tom."];
    await ui.type('english-dictation-words', wordsAndSentences.join('\n')); await ui.field('english-dictation-save').fire('click');
    await ui.chooseList('unit-02');
    assert.equal(ui.field('english-dictation-words').value, '');
    assert.equal(ui.field('english-dictation-lesson-title').textContent, 'Unit 2 · My classmates');
    const second = ['classmate', 'She often helps me.'];
    await ui.type('english-dictation-words', second.join('\n')); await ui.field('english-dictation-save').fire('click');
    await ui.chooseList('unit-01');
    assert.equal(ui.field('english-dictation-words').value, wordsAndSentences.join('\n'));
    const lists = ui.state.wordlistsByBook.get(textbookId);
    assert.deepEqual(lists.get('unit-01').words.map((word) => word.text), wordsAndSentences);
    assert.deepEqual(lists.get('unit-02').words.map((word) => word.text), second);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), ['apple', 'Where is my schoolbag?']);
});

test('switching textbook and legacy folders preserves their drafts and a resumed run retains its original unit source', async () => {
    const storage = new Map(); const ui = englishDictationUI({ books: englishBooks(), storage });
    ui.state.wordlistsByBook.set(textbookId, new Map([['unit-01', textbookList('unit-01', ['school'], 1)]]));
    await ui.api.open(); await ui.chooseList('unit-01');
    const textbookDraft = "Let's keep this textbook phrase, please.";
    await ui.type('english-dictation-words', textbookDraft);
    await ui.chooseBook(bookId);
    assert.equal(ui.field('english-dictation-words').value, 'apple\nWhere is my schoolbag?');
    await ui.type('english-dictation-words', 'A separate legacy draft.');
    await ui.chooseBook(textbookId); await ui.chooseList('unit-01');
    assert.equal(ui.field('english-dictation-words').value, textbookDraft);
    assert.ok([...storage.entries()].some(([key, value]) => key.includes(bookId) && value.includes('A separate legacy draft.')));
    await ui.type('english-dictation-repetitions', '1', 'change'); await ui.start();
    await ui.field('english-dictation-play').fire('click'); await ui.field('english-dictation-player-exit').fire('click');
    await ui.chooseBook(bookId);
    assert.equal(ui.field('english-dictation-words').value, 'A separate legacy draft.');
    await ui.field('english-dictation-resume').fire('click'); await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.state.audioRequests.at(-1).body.text, textbookDraft);
    await ui.finishItem(); await ui.field('english-dictation-next').fire('click');
    assert.match(ui.field('english-dictation-finish-label').textContent, /Unit 1.*My school/);
    assert.doesNotMatch(ui.field('english-dictation-finish-label').textContent, /默写内容/);
    await ui.markReviewWords([textbookDraft]); await ui.field('english-dictation-save-mistakes').fire('click');
    const saved = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.equal(saved.body.items[0].book_id, textbookId); assert.equal(saved.body.items[0].lesson_id, 'unit-01');
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), ['apple', 'Where is my schoolbag?']);
});

test('mistake units retain full context through merged playback, retry and removal without changing original lists', async () => {
    const ui = englishDictationUI({ books: englishBooks(), mistakes: [
        { book_id: textbookId, lesson_id: 'unit-01', words: ['school'] },
        { book_id: textbookId, lesson_id: 'unit-02', words: ['school'] },
    ] });
    ui.state.wordlistsByBook.set(textbookId, new Map([
        ['unit-01', textbookList('unit-01', ['school', 'library'], 1)],
        ['unit-02', textbookList('unit-02', ['classmate', 'school'], 1)],
    ]));
    await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.openMistakes();
    assert.match(ui.field('english-dictation-mistakes-groups').textContent, /Unit 1.*My school/);
    assert.match(ui.field('english-dictation-mistakes-groups').textContent, /Unit 2.*My classmates/);
    await ui.chooseMistakeLessons(['unit-01', 'unit-02']); await ui.field('english-dictation-mistakes-start').fire('click'); await finishRound(ui, 1);
    assert.deepEqual(ui.state.audioRequests.map((call) => call.body.text), ['school']);
    let review = ui.field('english-dictation-review-list');
    assert.equal(review.querySelectorAll('label').length, 1);
    assert.match(review.textContent, /Unit 1.*My school/); assert.match(review.textContent, /Unit 2.*My classmates/);
    assert.doesNotMatch(review.textContent, /默写内容/);
    await ui.field('english-dictation-retry-all').fire('click'); await finishRound(ui, 1);
    review = ui.field('english-dictation-review-list');
    assert.match(review.textContent, /Unit 1.*My school/); assert.match(review.textContent, /Unit 2.*My classmates/);
    await ui.markReviewWords(['school']); await ui.field('english-dictation-save-mistakes').fire('click');
    const saved = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.deepEqual(saved.body.items.map((item) => [item.book_id, item.lesson_id, item.words.map((word) => word.text)]), [
        [textbookId, 'unit-01', ['school']], [textbookId, 'unit-02', ['school']],
    ]);
    await ui.field('english-dictation-finish-back').fire('click'); await ui.openMistakes();
    const remove = ui.field('english-dictation-mistakes-groups').querySelectorAll('button').find((button) => /Unit 2.*My classmates.*移除 school/.test(button.getAttribute('aria-label') || ''));
    assert.ok(remove); await remove.fire('click');
    assert.deepEqual(ui.state.mistakeGroups(textbookId).map((group) => group.lesson_id), ['unit-01']);
    assert.deepEqual(ui.state.wordlistsByBook.get(textbookId).get('unit-01').words.map((word) => word.text), ['school', 'library']);
    assert.deepEqual(ui.state.wordlistsByBook.get(textbookId).get('unit-02').words.map((word) => word.text), ['classmate', 'school']);
});

test('old word and sentence local drafts remain read-only, copyable and correctly scoped without overwriting the consolidated cloud unit', async () => {
    const draftKey = (student, book, list) => `itorange-english-dictation-draft:${student}:${book}:${list}`;
    const rawWords = "school\nAlice's phrase, kept exactly."; const rawSentences = 'Where is it?\none | two';
    const store = new Map([
        [draftKey('alice', textbookId, 'unit-01-words'), JSON.stringify({ student: 'alice', book_id: textbookId, lesson_id: 'unit-01-words', raw: rawWords, base_revision: 3 })],
        [draftKey('alice', textbookId, 'unit-01-sentences'), JSON.stringify({ student: 'alice', book_id: textbookId, lesson_id: 'unit-01-sentences', raw: rawSentences, base_revision: 2 })],
        [draftKey('alice', textbookId, 'unit-02-words'), JSON.stringify({ student: 'alice', book_id: textbookId, lesson_id: 'unit-02-words', raw: 'Other Unit raw draft.', base_revision: 1 })],
        [draftKey('bob', textbookId, 'unit-01-words'), JSON.stringify({ student: 'bob', book_id: textbookId, lesson_id: 'unit-01-words', raw: 'Bob only local draft.', base_revision: 1 })],
        [draftKey('alice', bookId, 'unit-01-words'), JSON.stringify({ student: 'alice', book_id: bookId, lesson_id: 'unit-01-words', raw: 'Other book raw draft.', base_revision: 1 })],
    ]);
    const before = new Map(store);
    const ui = englishDictationUI({ books: englishBooks(), storage: store, isParent: true });
    ui.state.wordlistsByBook.set(textbookId, new Map([['unit-01', textbookList('unit-01', ['Cloud-only content.'], 7)]]));
    await ui.api.open(); await ui.chooseList('unit-01');
    const panel = ui.field('english-dictation-legacy-drafts');
    assert.ok(panel); assert.equal(panel.hidden, false);
    const copies = panel.querySelectorAll('textarea');
    assert.equal(copies.length, 2); assert.ok(copies.every((copy) => copy.readOnly));
    assert.deepEqual(copies.map((copy) => copy.value), [rawWords, rawSentences]);
    assert.equal(ui.field('english-dictation-words').value, 'Cloud-only content.');
    assert.equal(ui.state.calls.some((call) => call.method !== 'GET'), false);
    const copy = panel.querySelectorAll('button').find((button) => button.dataset.legacyLesson === 'unit-01-sentences');
    assert.ok(copy); await copy.fire('click');
    assert.equal(ui.state.clipboard, rawSentences);
    assert.equal(ui.field('english-dictation-words').value, 'Cloud-only content.');
    for (const [key, value] of before) assert.equal(store.get(key), value);
    await ui.type('english-dictation-words', rawSentences); await ui.field('english-dictation-save').fire('click');
    assert.deepEqual(ui.state.wordlistsByBook.get(textbookId).get('unit-01').words.map((word) => word.text), rawSentences.split('\n'));
    for (const [key, value] of before) assert.equal(store.get(key), value, 'Saving the new unit must not delete its old recoverable drafts');
    await ui.chooseList('unit-02');
    const second = ui.field('english-dictation-legacy-drafts').querySelectorAll('textarea');
    assert.equal(second.length, 1); assert.equal(second[0].value, 'Other Unit raw draft.');
    await ui.chooseBook(bookId);
    const other = ui.field('english-dictation-legacy-drafts');
    assert.ok(!other || other.hidden || !other.querySelectorAll('textarea').length);
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    await ui.api.open(); await ui.chooseList('unit-01');
    const bob = ui.field('english-dictation-legacy-drafts').querySelectorAll('textarea');
    assert.equal(bob.length, 1); assert.equal(bob[0].value, 'Bob only local draft.');
    assert.doesNotMatch(ui.field('english-dictation-legacy-drafts').textContent, /Alice|Other Unit|Other book/);

    const previousBooks = englishBooks();
    previousBooks[0].lessons = [
        { id: 'unit-01-words', title: '单词与短语', unit: 'Unit 1 · My school', number: null, custom: false },
        { id: 'unit-01-sentences', title: '句子', unit: 'Unit 1 · My school', number: null, custom: false },
    ];
    const stalePage = englishDictationUI({ books: previousBooks });
    stalePage.state.wordlistsByBook.set(textbookId, new Map([['unit-01-words', textbookList('unit-01-words', ['Old saved word.'], 1)]]));
    await stalePage.api.open(); await stalePage.chooseList('unit-01-words');
    const pendingRaw = "Don't lose this old-page draft, please.\none | raw line";
    await stalePage.type('english-dictation-words', pendingRaw);
    stalePage.state.routes[prefix + '/wordlists/' + textbookId + '/unit-01-words'] = (call) => {
        if (call.method === 'PUT') throw Object.assign(new Error('目录已更新'), { status: 409, code: 'catalog_updated' });
        return stalePage.state.defaultReply(call);
    };
    await stalePage.field('english-dictation-save').fire('click');
    assert.equal(stalePage.field('english-dictation-words').value, pendingRaw);
    assert.equal(stalePage.field('english-dictation-load-cloud').hidden, true);
    assert.equal(stalePage.field('english-dictation-keep-cloud').hidden, true);
    assert.equal(stalePage.field('english-dictation-refresh-catalog').hidden, false);
    const oldKey = draftKey('alice', textbookId, 'unit-01-words');
    const originalBackup = stalePage.storage.get(oldKey);
    assert.equal(JSON.parse(originalBackup).raw, pendingRaw);
    stalePage.state.books = englishBooks();
    stalePage.state.wordlistsByBook.get(textbookId).set('unit-01', textbookList('unit-01', ['Already merged server content.'], 4));
    await stalePage.field('english-dictation-refresh-catalog').fire('click');
    assert.equal(stalePage.field('english-dictation-lessons').querySelectorAll('button').length, 10);
    await stalePage.chooseList('unit-01');
    assert.equal(stalePage.field('english-dictation-words').value, 'Already merged server content.');
    assert.equal(stalePage.storage.get(oldKey), originalBackup);
    const oldCopy = stalePage.field('english-dictation-legacy-drafts').querySelectorAll('button').find((button) => button.dataset.legacyLesson === 'unit-01-words');
    assert.ok(oldCopy); await oldCopy.fire('click');
    assert.equal(stalePage.state.clipboard, pendingRaw);
    assert.equal(stalePage.field('english-dictation-words').value, 'Already merged server content.');
    assert.equal(stalePage.state.calls.filter((call) => call.method === 'PUT').length, 1, 'Refreshing the directory cannot force an obsolete draft into the consolidated cloud list');
});

test('a consolidated unit can retain and review all 2000 existing mistakes without truncation or silently marking unheard entries', async () => {
    const entries = Array.from({ length: 2000 }, (_, index) => 'old mistake ' + index);
    const ui = englishDictationUI({ books: englishBooks(), mistakes: [{ book_id: textbookId, lesson_id: 'unit-01', words: entries }] });
    await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.openMistakes();
    assert.match(ui.field('english-dictation-mistakes-count').textContent, /2000/);
    assert.match(ui.field('english-dictation-mistakes-groups').textContent, /old mistake 1999/);
    await ui.chooseMistakeLessons(['unit-01']); await ui.field('english-dictation-mistakes-start').fire('click');
    await ui.field('english-dictation-play').fire('click'); await ui.finishItem();
    await ui.field('english-dictation-player-exit').fire('click'); await ui.field('english-dictation-end-run').fire('click');
    const review = ui.field('english-dictation-review-list').querySelectorAll('label');
    assert.equal(review.length, 2000); assert.equal(review[0].querySelector('input').disabled, false);
    assert.equal(review.at(-1).querySelector('input').disabled, true);
    const heard = review[0].querySelector('input'); heard.checked = true; await heard.fire('change');
    await ui.field('english-dictation-save-mistakes').fire('click');
    const save = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.deepEqual(save.body.items[0].words.map((word) => word.text), ['old mistake 0']);
    assert.equal(ui.state.mistakeGroups(textbookId)[0].words.length, 2000);
});


const englishVoiceKey = 'itorange-english-dictation-voice';

async function editEnglishPronunciation(ui, text, lessonId = null) {
    const container = ui.field(lessonId ? 'english-dictation-mistakes-groups' : 'english-dictation-word-preview');
    const button = container.querySelectorAll('button').find((item) => item.dataset.action === 'edit-spoken' && item.dataset.word === text
        && (!lessonId || item.dataset.lesson === lessonId));
    assert.ok(button, `Missing pronunciation editor for ${lessonId || 'wordlist'}/${text}`);
    await button.fire('click');
    const form = container.querySelector('.english-dictation-spoken-editor');
    assert.ok(form, 'Opening pronunciation correction exposes an inline form');
    return { form, input: form.querySelector('[data-action="spoken-input"]'),
        button: (action) => { const control = form.querySelector(`[data-action="${action}-spoken"]`); assert.ok(control, 'Missing correction action ' + action); return control; } };
}

test('English device voice preference survives late voices, URI changes and account reset while each started round keeps its voice', async () => {
    const chinesePreference = { voiceURI: 'cn', name: 'Mandarin', lang: 'zh-CN' };
    const saved = { voiceURI: 'old-uri', name: 'My English', lang: 'en-GB' };
    const storage = new Map([[englishVoiceKey, JSON.stringify(saved)], ['itorange-chinese-dictation-voice', JSON.stringify(chinesePreference)]]);
    const basic = { name: 'English basic', lang: 'en-US', voiceURI: 'basic' };
    const preferred = { name: saved.name, lang: 'en_GB', voiceURI: 'new-uri' };
    const natural = { name: 'Samantha Premium', lang: 'en-US', voiceURI: 'natural' };
    const ui = englishDictationUI({ storage, voices: [] }); await ui.api.open();
    assert.equal(ui.field('english-dictation-voice').disabled, true);
    assert.deepEqual(JSON.parse(storage.get(englishVoiceKey)), saved);
    await ui.voicesChanged([basic]); assert.deepEqual(JSON.parse(storage.get(englishVoiceKey)), saved);
    await ui.voicesChanged([basic, preferred, natural]);
    assert.equal(ui.field('english-dictation-voice').value, preferred.voiceURI);
    await ui.type('english-dictation-voice', basic.voiceURI, 'change');
    assert.deepEqual(JSON.parse(storage.get(englishVoiceKey)), { voiceURI: basic.voiceURI, name: basic.name, lang: basic.lang });
    ui.state.audioStatus = 503; await ui.type('english-dictation-repetitions', '1', 'change'); await ui.start();
    await ui.voicesChanged([natural]); await ui.field('english-dictation-play').fire('click');
    assert.strictEqual(ui.state.spoken[0].voice, basic);
    assert.equal(ui.state.spoken[0].rate, 1);
    ui.api.reset(); await ui.api.open(); await ui.voicesChanged([{ ...basic, voiceURI: 'basic-after-reset' }, natural]);
    assert.equal(ui.field('english-dictation-voice').value, 'basic-after-reset');
    assert.deepEqual(JSON.parse(storage.get('itorange-chinese-dictation-voice')), chinesePreference);
    const automatic = englishDictationUI({ voices: [basic] }); await automatic.api.open();
    await automatic.voicesChanged([basic, natural]); assert.equal(automatic.field('english-dictation-voice').value, natural.voiceURI);
});

test('English inline correction previews authenticated draft audio, cancels safely and saves or restores pronunciation without changing raw rows', async () => {
    const ui = englishDictationUI({ words: ['one | two', 'Read the book.'] }); await ui.api.open();
    const raw = 'one | two\nRead the book.\nnew phrase'; await ui.type('english-dictation-words', raw);
    let editor = await editEnglishPronunciation(ui, 'one | two');
    assert.equal(editor.input.maxLength, 1000, 'The browser allows UTF-16 pairs while validation enforces 500 Unicode characters');
    editor.input.value = 'one or two'; await editor.input.fire('input'); await editor.button('preview').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'one or two' });
    assert.equal(ui.state.audioRequests.at(-1).headers.Authorization, 'Bearer alice-token');
    assert.equal(ui.field('english-dictation-words').value, raw);
    await editor.button('cancel').fire('click');
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
    assert.equal(ui.field('english-dictation-words').value, raw);
    editor = await editEnglishPronunciation(ui, 'one | two');
    assert.match(editor.form.textContent, /整份|全部|整个|当前.*清单/);
    editor.input.value = 'one or two'; await editor.input.fire('input'); await editor.button('save').fire('click');
    assert.deepEqual(ui.state.calls.findLast((call) => call.method === 'PUT').body.words, [
        { text: 'one | two', spoken_text: 'one or two' }, { text: 'Read the book.', spoken_text: 'Read the book.' }, { text: 'new phrase', spoken_text: 'new phrase' },
    ]);
    assert.equal(ui.field('english-dictation-words').value, raw, 'A literal separator remains written text, never an alias encoding');
    editor = await editEnglishPronunciation(ui, 'one | two'); await editor.button('restore').fire('click');
    assert.equal(ui.state.wordlists.get('default-list').words[0].spoken_text, 'one | two');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 2);
});

test('failed English pronunciation saves and 409 reloads retain private spoken overrides until an explicit cloud choice', async () => {
    const storage = new Map(); const ui = englishDictationUI({ storage, words: ['read', 'one | two'] }); await ui.api.open();
    ui.state.routes[wordPath()] = (call) => { if (call.method === 'PUT') throw new Error('读音保存网络失败'); return ui.state.defaultReply(call); };
    let editor = await editEnglishPronunciation(ui, 'read');
    for (const invalid of ['re\nad', 're\u200bad', 'a'.repeat(501)]) {
        editor.input.value = invalid; await editor.input.fire('input'); await editor.button('save').fire('click');
        assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
    }
    editor.input.value = 'red'; await editor.input.fire('input'); await editor.button('save').fire('click');
    assert.equal(ui.root.querySelector('[data-action="spoken-input"]').value, 'red');
    const key = `itorange-english-dictation-draft:alice:${bookId}:default-list`;
    const draft = JSON.parse(storage.get(key));
    assert.equal(draft.raw, 'read\none | two'); assert.deepEqual(draft.spoken_overrides, [{ text: 'read', spoken_text: 'red' }]);
    const restored = englishDictationUI({ storage, words: ['read', 'one | two'] }); await restored.api.open();
    editor = await editEnglishPronunciation(restored, 'read'); assert.equal(editor.input.value, 'red');
    restored.state.wordlists.get('default-list').revision = 2;
    restored.state.wordlists.get('default-list').words[0].spoken_text = 'reed';
    restored.state.routes[wordPath()] = (call) => { if (call.method === 'PUT') throw Object.assign(new Error('版本冲突'), { status: 409 }); return restored.state.defaultReply(call); };
    await editor.button('save').fire('click');
    assert.equal(restored.field('english-dictation-conflict').hidden, false);
    assert.equal(JSON.parse(storage.get(key)).base_revision, 1);
    assert.deepEqual(JSON.parse(storage.get(key)).spoken_overrides, [{ text: 'read', spoken_text: 'red' }]);
    const refreshed = englishDictationUI({ storage, revision: 2, words: [{ text: 'read', spoken_text: 'reed' }, 'one | two'] }); await refreshed.api.open();
    assert.equal(refreshed.field('english-dictation-conflict').hidden, false);
    assert.match(refreshed.field('english-dictation-word-preview').textContent, /red/);
    await refreshed.field('english-dictation-keep-cloud').fire('click'); assert.ok(storage.has(key));
    await refreshed.field('english-dictation-confirm-cloud').fire('click'); assert.equal(storage.has(key), false);
    editor = await editEnglishPronunciation(refreshed, 'read'); assert.equal(editor.input.value, 'reed');
    assert.equal(refreshed.field('english-dictation-words').value, 'read\none | two');
});

test('pending English pronunciation saves and previews cannot change a switched account or start late audio', async () => {
    const ui = englishDictationUI({ words: ['read'] }); await ui.api.open();
    let editor = await editEnglishPronunciation(ui, 'read'); editor.input.value = 'red'; await editor.input.fire('input');
    const previewGate = deferred(); ui.state.audioFetch = () => previewGate.promise;
    const preview = editor.button('preview').fire('click'); await ui.flush();
    const previewCall = ui.state.audioRequests.at(-1);
    const saveGate = deferred(); let savedCall;
    ui.state.routes[wordPath()] = (call) => { if (call.method === 'PUT') { savedCall = call; return saveGate.promise; } return ui.state.defaultReply(call); };
    const saving = editor.button('save').fire('click'); await ui.flush();
    assert.ok(savedCall);
    await editor.button('save').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 1, 'Repeated save while busy sends one write');
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    delete ui.state.routes[wordPath()]; await ui.api.open();
    assert.equal(previewCall.signal.aborted, true); assert.equal(savedCall.signal.aborted, true);
    previewGate.resolve(ui.state.audioResponse()); saveGate.resolve(ui.state.defaultReply(savedCall));
    await preview; await saving; await ui.flush();
    assert.equal(ui.state.audioPlayed.length, 0);
    assert.equal(ui.field('english-dictation-words').value, '');
    assert.equal(ui.root.querySelector('.english-dictation-spoken-editor'), null);
    assert.equal(ui.state.wordlistsByStudent.get('bob').get(bookId).get('default-list')?.words.length || 0, 0);
    assert.equal(ui.state.wordlists.get('default-list').words[0].spoken_text, 'red', 'The already authorized write stays scoped to the old learner');
    assert.equal([...ui.storage.keys()].some((key) => key.includes(':bob:')), false);
});

test('editing one English mistake pronunciation updates only its source and preserves the original lists and frozen review round', async () => {
    const ui = englishDictationUI({ words: ['read'], mistakes: [
        { lesson_id: 'default-list', words: ['read'] }, { lesson_id: 'custom-2', words: ['read'] },
    ] });
    const originalList = clone(ui.state.wordlists.get('default-list')); const originalGroups = ui.state.mistakeGroups();
    await ui.api.open(); await ui.type('english-dictation-repetitions', '1', 'change'); await ui.openMistakes();
    await ui.chooseMistakeLessons(['default-list', 'custom-2']); await ui.field('english-dictation-mistakes-start').fire('click');
    await ui.field('english-dictation-player-exit').fire('click');
    const editor = await editEnglishPronunciation(ui, 'read', 'default-list');
    editor.input.value = 'red'; await editor.input.fire('input'); await editor.button('save').fire('click');
    const saved = ui.state.calls.findLast((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.deepEqual(saved.body.items, [{ book_id: bookId, lesson_id: 'default-list', words: [{ text: 'read', spoken_text: 'red' }] }]);
    const groups = ui.state.mistakeGroups();
    assert.equal(groups[0].words[0].spoken_text, 'red'); assert.equal(groups[0].words[0].added_at, originalGroups[0].words[0].added_at);
    assert.deepEqual(groups[1], originalGroups[1]); assert.deepEqual(ui.state.wordlists.get('default-list'), originalList);
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
    await ui.field('english-dictation-resume').fire('click'); await finishRound(ui, 1);
    assert.deepEqual(ui.state.audioRequests.map((call) => call.body.text), ['read']);
});


test('English audio prewarming uses the saved pronunciation snapshot and cannot delay saving, correction, starting or manual playback', { timeout: 3000 }, async () => {
    const ui = englishDictationUI({ capabilities: { kokoro: true, prepare: true }, words: [
        { text: 'read', spoken_text: 'red' }, { text: 'red', spoken_text: 'red' }, 'one | two',
    ] });
    const queue = deferred(); ui.state.routes[prefix + '/audio/prepare'] = () => queue.promise;
    await ui.api.open(); await ui.flush();
    await ui.type('english-dictation-words', 'read\nred\none | two\nnew phrase'); await ui.field('english-dictation-save').fire('click');
    assert.deepEqual(ui.state.calls.findLast((call) => call.url === prefix + '/audio/prepare').body, { texts: ['red', 'one | two', 'new phrase'] });
    assert.equal(ui.state.wordlists.get('default-list').revision, 2);
    assert.equal(ui.field('english-dictation-save').disabled, false);
    let editor = await editEnglishPronunciation(ui, 'read'); editor.input.value = 'reed'; await editor.input.fire('input'); await editor.button('save').fire('click');
    assert.deepEqual(ui.state.calls.findLast((call) => call.url === prefix + '/audio/prepare').body, { texts: ['reed', 'red', 'one | two', 'new phrase'] });
    await ui.start();
    assert.equal(ui.field('english-dictation-player').hidden, false);
    assert.equal(ui.state.audioRequests.length, 0, 'Background preparation never starts speech');
    assert.equal(ui.state.audioPlayed.length, 0);
    queue.reject(new Error('预加载队列暂不可用')); await ui.flush();
    assert.equal(ui.field('english-dictation-player').hidden, false);
    assert.doesNotMatch(ui.field('english-dictation-message').textContent, /预加载队列暂不可用/);
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'reed' });
    assert.equal(ui.state.audioPlayed.length, 1);
});

test('large English mistake rounds keep all entries while prewarming only the first 400 distinct spoken texts', async () => {
    const words = Array.from({ length: 450 }, (_, index) => ({ text: 'word-' + index, spoken_text: 'spoken-' + (index === 1 ? 0 : index) }));
    const ui = englishDictationUI({ capabilities: { kokoro: true, prepare: true }, mistakes: [{ lesson_id: 'default-list', words }] });
    const original = clone(ui.state.wordlists.get('default-list'));
    await ui.api.open(); await ui.flush(); await ui.openMistakes(); await ui.chooseMistakeLessons(['default-list']);
    await ui.field('english-dictation-mistakes-start').fire('click');
    const prepared = ui.state.calls.findLast((call) => call.url === prefix + '/audio/prepare');
    assert.ok(prepared, 'Starting notebook review queues a pronunciation snapshot');
    assert.deepEqual(prepared.body.texts, [...new Set(words.map((word) => word.spoken_text))].slice(0, 400));
    assert.match(ui.field('english-dictation-position').textContent, /450/);
    assert.equal(ui.state.audioRequests.length, 0);
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
    assert.deepEqual(ui.state.wordlists.get('default-list'), original);
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'spoken-0' });
});

test('English preparation capabilities remain optional and refreshed replies cannot cross account boundaries', { timeout: 3000 }, async () => {
    const ui = englishDictationUI(); const capabilityGate = deferred();
    ui.state.routes[prefix + '/audio/capabilities'] = () => capabilityGate.promise;
    await ui.api.open(); await ui.start();
    assert.equal(ui.field('english-dictation-player').hidden, false, 'A pending optional capability lookup cannot block the run');
    await ui.api.open();
    assert.ok(ui.state.calls.some((call) => call.url === prefix + '/audio/capabilities' && call.student === 'alice'));
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    delete ui.state.routes[prefix + '/audio/capabilities']; await ui.api.open();
    await ui.type('english-dictation-words', 'Bob private phrase.'); await ui.start();
    capabilityGate.resolve({ kokoro: true, prepare: true }); await ui.flush();
    assert.ok(ui.state.calls.some((call) => call.url === prefix + '/audio/capabilities' && call.student === 'bob'));
    assert.equal(ui.state.calls.some((call) => call.url === prefix + '/audio/prepare'), false);
    assert.equal(ui.state.audioRequests.length, 0);
    assert.doesNotMatch(ui.visibleText(), /apple|Where is my schoolbag/);
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'Bob private phrase.' });
    assert.equal(ui.state.audioRequests.at(-1).headers.Authorization, 'Bearer bob-token');
    const failed = englishDictationUI(); failed.state.routes[prefix + '/audio/capabilities'] = () => { throw new Error('optional capabilities unavailable'); };
    await failed.api.open(); await failed.start(); await failed.field('english-dictation-play').fire('click');
    assert.equal(failed.state.audioPlayed.length, 1, 'Capability failure preserves the established server audio path');
    assert.doesNotMatch(failed.field('english-dictation-message').textContent, /optional capabilities unavailable/);
});


test('an English recording that ignores abort and arrives after timeout cannot overlap the device fallback', { timeout: 3000 }, async () => {
    for (const stage of ['response', 'blob']) {
        const ui = englishDictationUI(); const gate = deferred();
        ui.state.audioFetch = () => stage === 'response' ? gate.promise : { ...ui.state.audioResponse(), blob: () => gate.promise };
        await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
        await ui.tick(24999); assert.equal(ui.state.spoken.length, 0);
        await ui.tick(1); assert.equal(ui.state.audioRequests[0].signal.aborted, true); assert.equal(ui.state.spoken.length, 1);
        gate.resolve(stage === 'response' ? ui.state.audioResponse() : new Blob(['RIFF-new-WAVE'], { type: 'audio/wav' })); await ui.flush();
        assert.equal(ui.state.audioPlayed.length, 0, stage + ' arriving late must not overlap the active device utterance');
        assert.equal(ui.state.objectUrls.size, 0); assert.equal(ui.state.spoken.length, 1);
        await ui.finishSpeech(); await ui.tick(700); assert.equal(ui.state.spoken.length, 2);
        assert.equal(ui.state.audioPlayed.length, 0);
    }
});


test('English manual replays and previews request the current server provider instead of replaying a blob from before the admin toggle', async () => {
    const ui = englishDictationUI(); let provider = 'kokoro';
    ui.state.audioFetch = () => ui.state.audioResponse(200, { blob: new Blob(['RIFF-' + provider + '-WAVE'], { type: 'audio/wav' }) });
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    const firstAudio = ui.state.currentAudio, firstBlob = ui.state.objectUrls.get(firstAudio.src);
    await ui.finishItem(); assert.equal(ui.state.audioRequests.length, 1); assert.equal(ui.state.audioPlayed.length, 2);
    assert.strictEqual(ui.state.audioPlayed[1].audio, firstAudio, 'One listening action repeats its fetched clip twice');
    provider = 'piper'; await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.state.audioRequests.length, 2, 'A new listening action always reaches the server gate');
    assert.deepEqual(ui.state.audioRequests[1].body, { text: 'apple' });
    const secondAudio = ui.state.currentAudio, secondBlob = ui.state.objectUrls.get(secondAudio.src);
    assert.notStrictEqual(secondAudio, firstAudio); assert.match(await firstBlob.text(), /kokoro/); assert.match(await secondBlob.text(), /piper/);
    await ui.finishItem(); assert.equal(ui.state.audioRequests.length, 2); assert.equal(ui.state.audioPlayed.length, 4);
    assert.equal(ui.state.spoken.length, 0); assert.equal(ui.state.objectUrls.size, 0);
    await ui.field('english-dictation-player-exit').fire('click');
    const preview = () => ui.field('english-dictation-word-preview').querySelectorAll('button').find((button) => button.getAttribute('aria-label') === '试听 apple');
    await preview().fire('click'); assert.equal(ui.state.audioRequests.length, 3); await ui.finishAudio();
    provider = 'kokoro'; await preview().fire('click'); assert.equal(ui.state.audioRequests.length, 4);
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'apple' }); assert.equal(ui.state.audioRequests.at(-1).headers.Authorization, 'Bearer alice-token');
});


test('English saving and starting refresh preparation capabilities after admin toggles without blocking the learner', async () => {
    const ui = englishDictationUI(); await ui.api.open();
    const prepared = () => ui.state.calls.filter((call) => call.url === prefix + '/audio/prepare');
    await ui.type('english-dictation-words', 'first phrase'); await ui.field('english-dictation-save').fire('click');
    assert.equal(prepared().length, 0);
    ui.state.capabilities = { kokoro: true, prepare: true };
    await ui.type('english-dictation-words', 'second phrase'); await ui.field('english-dictation-save').fire('click');
    assert.deepEqual(prepared().at(-1)?.body, { texts: ['second phrase'] }, 'A fresh enabled capability result prewarms the newly saved content');
    const before = prepared().length;
    ui.state.capabilities = { kokoro: false, prepare: false };
    await ui.type('english-dictation-words', 'third phrase'); await ui.field('english-dictation-save').fire('click');
    assert.equal(prepared().length, before, 'An old enabled result cannot enqueue after the current admin setting is off');
    assert.equal(ui.field('english-dictation-save').disabled, false);
    await ui.start(); assert.equal(ui.field('english-dictation-player').hidden, false); assert.equal(prepared().length, before);
    await ui.field('english-dictation-player-exit').fire('click'); ui.state.capabilities = { kokoro: true, prepare: true };
    await ui.start(); assert.deepEqual(prepared().at(-1)?.body, { texts: ['third phrase'] });
    assert.equal(ui.field('english-dictation-player').hidden, false); assert.equal(ui.state.audioRequests.length, 0); assert.equal(ui.state.spoken.length, 0);
});

test('a linked parent directly adds saved words and sentences without a run or saving the editor draft', async () => {
    const ui = englishDictationUI({ isParent: true, words: [{ text: 'Apple', spoken_text: 'an apple' }, 'Where is my bag?'] });
    await ui.api.open(); await ui.type('english-dictation-words', 'unsaved child draft'); await ui.openMistakes();
    await ui.field('english-dictation-mistakes-add').fire('click');
    assert.equal(ui.field('english-dictation-mistakes-add-panel').hidden, false);
    assert.equal(ui.field('english-dictation-mistakes-add-words').querySelectorAll('input').length, 2);
    assert.doesNotMatch(ui.field('english-dictation-mistakes-add-words').textContent, /unsaved/);
    await ui.field('english-dictation-mistakes-add-select-all').fire('click');
    await ui.field('english-dictation-mistakes-add-submit').fire('click');
    const post = ui.state.calls.find((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    assert.equal(post.body.preserve_existing, true);
    assert.deepEqual(post.body.items[0].words, [{ text: 'Apple', spoken_text: 'an apple' }, { text: 'Where is my bag?', spoken_text: 'Where is my bag?' }]);
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 0);
    assert.equal(ui.state.audioRequests.length, 0);
    assert.match(ui.field('english-dictation-mistakes-groups').textContent, /Apple.*Where is my bag/);
    assert.match(ui.field('english-dictation-mistakes-status').textContent, /共 1 份清单，2 条错题/);
    assert.ok(ui.field('english-dictation-mistakes-add-words').querySelectorAll('input').every((input) => input.disabled));
    await ui.field('english-dictation-mistakes-add-close').fire('click'); await ui.field('english-dictation-mode-lessons').fire('click');
    assert.equal(ui.field('english-dictation-words').value, 'unsaved child draft');
});

test('direct additions skip existing mistakes and atomically preserve a concurrently corrected pronunciation', async () => {
    const ui = englishDictationUI({ words: [{ text: 'Apple', spoken_text: 'source apple' }, 'Pear'], mistakes: [{ lesson_id: 'default-list', words: [{ text: 'Apple', spoken_text: 'corrected apple' }] }] });
    await ui.api.open(); await ui.openMistakes(); await ui.field('english-dictation-mistakes-add').fire('click');
    const checks = ui.field('english-dictation-mistakes-add-words').querySelectorAll('input');
    assert.equal(checks[0].disabled, true); assert.match(ui.field('english-dictation-mistakes-add-words').textContent, /已加入，保留原读音/);
    assert.match(checks[0].parentElement.textContent, /朗读：corrected apple/);
    assert.doesNotMatch(checks[0].parentElement.textContent, /source apple/);
    await ui.field('english-dictation-mistakes-add-select-all').fire('click');
    ui.state.seedMistakes([{ lesson_id: 'default-list', words: [{ text: 'Apple', spoken_text: 'corrected apple' }, { text: 'Pear', spoken_text: 'another page correction' }] }]);
    await ui.field('english-dictation-mistakes-add-submit').fire('click');
    const saved = ui.state.mistakeGroups()[0].words;
    assert.equal(saved.find((word) => word.text === 'Pear').spoken_text, 'another page correction');
    assert.equal(saved.find((word) => word.text === 'Apple').spoken_text, 'corrected apple');
    assert.equal(ui.state.wordlists.get('default-list').words[0].spoken_text, 'source apple');
});

test('direct-add failure keeps the selection and retry, while empty saved lists explain how to prepare content', async () => {
    const ui = englishDictationUI({ words: ['Pear'] }); await ui.api.open(); await ui.openMistakes(); await ui.field('english-dictation-mistakes-add').fire('click');
    await ui.field('english-dictation-mistakes-add-select-all').fire('click');
    const gate = deferred(); ui.state.routes[prefix + '/mistakes'] = () => gate.promise;
    const pending = ui.field('english-dictation-mistakes-add-submit').fire('click'); await ui.flush();
    assert.equal(ui.field('english-dictation-book').disabled, true);
    await ui.field('english-dictation-mistakes-add-submit').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.url === prefix + '/mistakes').length, 1);
    gate.reject(new Error('服务暂不可用')); await pending;
    assert.equal(ui.field('english-dictation-mistakes-add-words').querySelector('input').checked, true);
    assert.match(ui.field('english-dictation-mistakes-add-status').textContent, /仍保留.*重试/);
    delete ui.state.routes[prefix + '/mistakes']; await ui.field('english-dictation-mistakes-add-submit').fire('click');
    assert.equal(ui.state.mistakeGroups()[0].words[0].text, 'Pear');
    const empty = englishDictationUI({ words: [], revision: 0 }); await empty.api.open(); await empty.openMistakes(); await empty.field('english-dictation-mistakes-add').fire('click');
    assert.match(empty.field('english-dictation-mistakes-add-status').textContent, /先.*录入并保存/);
    assert.equal(empty.field('english-dictation-mistakes-add-submit').disabled, true);
});

test('late direct-add list reads and submissions cannot reopen a departed view or expose a previous learner', async () => {
    const ui = englishDictationUI({ words: ['Private word'] }); await ui.api.open(); await ui.openMistakes();
    const lists = deferred(); ui.state.routes[prefix + '/wordlists?book_id=' + bookId] = () => lists.promise;
    const opening = ui.field('english-dictation-mistakes-add').fire('click'); await ui.flush();
    ui.api.leaveView(); lists.resolve({ items: [clone(ui.state.wordlists.get('default-list'))] }); await opening;
    assert.equal(ui.field('english-dictation-mistakes-add-panel').hidden, true);
    assert.equal(ui.field('english-dictation-mistakes-add-words').textContent, '');
    delete ui.state.routes[prefix + '/wordlists?book_id=' + bookId]; await ui.api.open(); await ui.field('english-dictation-mistakes-add').fire('click');
    await ui.field('english-dictation-mistakes-add-select-all').fire('click');
    const post = deferred(); ui.state.routes[prefix + '/mistakes'] = () => post.promise;
    const saving = ui.field('english-dictation-mistakes-add-submit').fire('click'); await ui.flush();
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 }; await ui.api.open();
    post.resolve({ added_count: 1, existing_count: 0 }); await saving;
    assert.equal(ui.field('english-dictation-mistakes-add-panel').hidden, true);
    assert.doesNotMatch(ui.visibleText(), /Private word/);
    assert.equal(ui.field('english-dictation-book').disabled, false);
});

test('direct-add textbook selection keeps Unit labels and clears old choices when switching books', async () => {
    const ui = englishDictationUI({ books: englishBooks() });
    ui.state.wordlistsByBook.set(textbookId, new Map([['unit-01', textbookList('unit-01', ['school'], 1)], ['unit-02', textbookList('unit-02', ['teacher'], 1)]]));
    await ui.api.open(); await ui.openMistakes(); await ui.field('english-dictation-mistakes-add').fire('click');
    assert.match(ui.field('english-dictation-mistakes-add-lesson').options[0].textContent, /Unit 1/);
    await ui.type('english-dictation-mistakes-add-lesson', 'unit-02', 'change');
    assert.equal(ui.field('english-dictation-mistakes-add-words').querySelector('input').value, 'teacher');
    await ui.field('english-dictation-mistakes-add-select-all').fire('click'); await ui.field('english-dictation-mistakes-add-submit').fire('click');
    assert.equal(ui.state.mistakeGroups(textbookId)[0].lesson_id, 'unit-02');
    await ui.chooseBook(bookId);
    assert.equal(ui.field('english-dictation-mistakes-add-panel').hidden, true);
    assert.equal(ui.field('english-dictation-mistakes-add-words').textContent, '');
    await ui.field('english-dictation-mistakes-add').fire('click');
    assert.deepEqual(ui.field('english-dictation-mistakes-add-words').querySelectorAll('input').map((input) => input.value), ['apple', 'Where is my schoolbag?']);
});

function dictationSelectionInputs(ui) {
    return ui.field('english-dictation-word-preview').querySelectorAll('input')
        .filter((input) => input.dataset.action === 'select-word');
}

async function chooseDictationEntries(ui, entries) {
    for (const input of dictationSelectionInputs(ui)) {
        input.checked = entries.includes(input.dataset.word);
        await input.fire('change');
    }
}

test('direct English dictation freezes only selected draft entries without saving or discarding the draft', async () => {
    const storage = new Map();
    const ui = englishDictationUI({ storage, words: ['old word', 'already learned'] });
    await ui.api.open();
    const raw = 'old word\nalready learned\nA newly added sentence.';
    await ui.type('english-dictation-words', raw);
    await chooseDictationEntries(ui, ['A newly added sentence.']);
    await ui.type('english-dictation-repetitions', '1', 'change');
    await ui.field('english-dictation-start-selected').fire('click');
    assert.equal(ui.field('english-dictation-player').hidden, false);
    assert.equal(ui.state.focused?.id, 'english-dictation-player-title');
    assert.equal(ui.field('english-dictation-position').textContent, '第 1 条 / 共 1 条');
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 0);
    assert.deepEqual(ui.state.wordlists.get('default-list').words.map((word) => word.text), ['old word', 'already learned']);
    assert.equal(ui.state.wordlists.get('default-list').revision, 1);
    const draft = JSON.parse(storage.get(`itorange-english-dictation-draft:alice:${bookId}:default-list`));
    assert.equal(draft.raw, raw);
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'A newly added sentence.' });
    await ui.finishItem(); await ui.field('english-dictation-next').fire('click');
    assert.equal(ui.field('english-dictation-review-list').querySelectorAll('label').length, 1);
    await ui.field('english-dictation-finish-back').fire('click');
    assert.equal(ui.field('english-dictation-words').value, raw);
    assert.deepEqual(dictationSelectionInputs(ui).filter((input) => input.checked).map((input) => input.dataset.word), ['A newly added sentence.']);
});

test('save-and-start saves the entire English list while practicing only its selected subset', async () => {
    const ui = englishDictationUI({ words: ['old word', 'known phrase'] }); await ui.api.open();
    await ui.type('english-dictation-words', 'old word\nknown phrase\nnew phrase');
    await chooseDictationEntries(ui, ['new phrase']);
    await ui.start();
    const saves = ui.state.calls.filter((call) => call.method === 'PUT');
    assert.equal(saves.length, 1);
    assert.deepEqual(saves[0].body.words.map((word) => word.text), ['old word', 'known phrase', 'new phrase']);
    assert.equal(ui.state.wordlists.get('default-list').revision, 2);
    assert.equal(ui.field('english-dictation-position').textContent, '第 1 条 / 共 1 条');
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'new phrase' });
});

test('an empty English dictation selection disables both starts and cannot accidentally save a draft', async () => {
    const ui = englishDictationUI(); await ui.api.open();
    await ui.type('english-dictation-words', 'apple\nWhere is my schoolbag?\nnew word');
    await ui.field('english-dictation-clear-selection').fire('click');
    assert.ok(dictationSelectionInputs(ui).every((input) => !input.checked));
    assert.equal(ui.field('english-dictation-start-selected').disabled, true);
    assert.equal(ui.field('english-dictation-start').disabled, true);
    assert.equal(ui.field('english-dictation-save').disabled, false);
    await ui.field('english-dictation-start-selected').fire('click'); await ui.start();
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
    assert.equal(ui.field('english-dictation-player').hidden, true);
    await ui.field('english-dictation-select-all').fire('click');
    assert.ok(dictationSelectionInputs(ui).every((input) => input.checked));
    assert.equal(ui.field('english-dictation-start-selected').disabled, false);
    assert.equal(ui.field('english-dictation-start').disabled, false);
});

test('appending English entries selects new text while retaining deselected existing words through reordering', async () => {
    const ui = englishDictationUI({ words: ['old word', 'still learning'] }); await ui.api.open();
    assert.ok(dictationSelectionInputs(ui).every((input) => input.checked));
    await chooseDictationEntries(ui, ['still learning']);
    await ui.type('english-dictation-words', 'still learning\nold word\nNew sentence.\nNew sentence.');
    const checks = dictationSelectionInputs(ui);
    assert.deepEqual(checks.map((input) => [input.dataset.word, input.checked]), [
        ['still learning', true], ['old word', false], ['New sentence.', true],
    ]);
    assert.equal(checks.length, 3, 'Repeated text has one selectable preview row');
    assert.equal(checks[0].getAttribute('aria-label'), '默写 still learning');
    assert.match(ui.field('english-dictation-selection-count').textContent, /2/);
    await ui.type('english-dictation-words', 'New sentence.\nold word');
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['New sentence.', true], ['old word', false],
    ]);
});

test('English preview rerenders and saved pronunciation corrections retain each existing checkbox choice', async () => {
    const ui = englishDictationUI({ words: ['read', 'known word'] }); await ui.api.open();
    await chooseDictationEntries(ui, ['read']);
    const editor = await editEnglishPronunciation(ui, 'read');
    editor.input.value = 'red'; await editor.input.fire('input'); await editor.button('save').fire('click');
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['read', true], ['known word', false],
    ]);
    assert.equal(ui.state.wordlists.get('default-list').words[0].spoken_text, 'red');
    const priorSaves = ui.state.calls.filter((call) => call.method === 'PUT').length;
    await ui.field('english-dictation-start-selected').fire('click');
    await ui.field('english-dictation-play').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'red' });
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, priorSaves);
});

test('English selections stay local to each list and cannot cross a student reset', async () => {
    const ui = englishDictationUI({ words: ['shared phrase', 'first only'] });
    ui.state.wordlists.set('custom-2', { book_id: bookId, lesson_id: 'custom-2',
        words: ['shared phrase', 'second only'].map((text) => ({ text, spoken_text: text })), word_count: 2, revision: 1 });
    await ui.api.open(); await chooseDictationEntries(ui, ['first only']);
    await ui.chooseList('custom-2');
    assert.ok(dictationSelectionInputs(ui).every((input) => input.checked));
    await chooseDictationEntries(ui, ['shared phrase']);
    await ui.chooseList('default-list');
    assert.deepEqual(dictationSelectionInputs(ui).filter((input) => input.checked).map((input) => input.dataset.word), ['first only']);
    await ui.chooseList('custom-2');
    assert.deepEqual(dictationSelectionInputs(ui).filter((input) => input.checked).map((input) => input.dataset.word), ['shared phrase']);
    ui.api.reset();
    ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 };
    const bobWords = ['shared phrase', 'second only'].map((text) => ({ text, spoken_text: text }));
    ui.state.wordlistsByStudent.set('bob', new Map([[bookId, new Map([['default-list', {
        book_id: bookId, lesson_id: 'default-list', words: bobWords, word_count: 2, revision: 1,
    }]])]]));
    await ui.api.open();
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['shared phrase', true], ['second only', true],
    ]);
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT'), false);
});

test('failed English save-and-start keeps selected entries and never opens the player', async () => {
    const ui = englishDictationUI({ words: ['old word'] }); await ui.api.open();
    await ui.type('english-dictation-words', 'old word\nnew word');
    await chooseDictationEntries(ui, ['new word']);
    ui.state.routes[wordPath()] = (call) => {
        if (call.method === 'PUT') throw new Error('暂时无法保存');
        return ui.state.defaultReply(call);
    };
    await ui.start();
    assert.equal(ui.field('english-dictation-player').hidden, true);
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['old word', false], ['new word', true],
    ]);
    assert.match(ui.field('english-dictation-message').textContent, /保存/);
    assert.equal(ui.field('english-dictation-words').value, 'old word\nnew word');
    assert.equal(ui.state.wordlists.get('default-list').revision, 1);
    assert.equal(ui.field('english-dictation-start-selected').disabled, false);
    await ui.field('english-dictation-start-selected').fire('click');
    assert.equal(ui.field('english-dictation-player').hidden, false);
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 1, 'Retrying practice directly never repeats the failed cloud write');
});

test('English practice selections remain scoped to their textbook when identical words appear in another book', async () => {
    const ui = englishDictationUI({ books: englishBooks(), words: ['shared phrase', 'legacy only'] });
    ui.state.wordlistsByBook.set(textbookId, new Map([['unit-01', textbookList('unit-01', ['shared phrase', 'unit only'], 1)]]));
    await ui.api.open(); await ui.chooseList('unit-01');
    await chooseDictationEntries(ui, ['unit only']);
    await ui.chooseBook(bookId);
    assert.ok(dictationSelectionInputs(ui).every((input) => input.checked));
    await chooseDictationEntries(ui, ['shared phrase']);
    await ui.chooseBook(textbookId); await ui.chooseList('unit-01');
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['shared phrase', false], ['unit only', true],
    ]);
    await ui.chooseBook(bookId);
    assert.deepEqual(dictationSelectionInputs(ui).map((input) => [input.dataset.word, input.checked]), [
        ['shared phrase', true], ['legacy only', false],
    ]);
});

async function jumpEnglish(ui, index) {
    await ui.type('english-dictation-jump-index', String(index));
    await ui.field('english-dictation-jump-go').fire('click');
}

test('a revealed English flashcard adds the original sentence without overwriting its corrected reading', async () => {
    const sentence = 'Where is my schoolbag?';
    const ui = englishDictationUI({ words: ['apple', { text: sentence, spoken_text: 'old reading' }],
        mistakes: [{ lesson_id: 'default-list', words: [{ text: sentence, spoken_text: 'new reading' }] }] });
    const field = (name) => ui.field(`english-dictation-${name}`);
    const posts = () => ui.state.calls.filter((call) => call.method === 'POST' && call.url === prefix + '/mistakes');
    await ui.api.open();
    await field('start-flashcards').fire('click');
    const add = field('flashcard-add');
    assert.equal(add.hidden, true);
    await add.fire('click'); await ui.finishItem();
    assert.equal(add.hidden, true);
    await ui.space();
    assert.equal(add.hidden, false);
    assert.equal(field('answer').hidden, true);
    await ui.space();
    assert.equal(add.hidden, true);
    await ui.finishItem(); await ui.space();
    assert.equal(posts().length, 0);
    await add.fire('click');
    assert.deepEqual(posts()[0].body, { preserve_existing: true, items: [{ book_id: bookId, lesson_id: 'default-list',
        words: [{ text: sentence, spoken_text: 'old reading' }] }] });
    assert.equal(ui.state.mistakeGroups()[0].words[0].spoken_text, 'new reading');
    assert.equal(field('flashcard-word').textContent, sentence);
    assert.equal(add.textContent, '已加入错题本');
    assert.equal(add.disabled, true);
    await add.fire('click');
    assert.equal(posts().length, 1);
    assert.equal(field('next').textContent, '完成复习');
    await field('next').fire('click');
    assert.equal(add.hidden, true);
    await field('retry-all').fire('click');
    assert.equal(add.hidden, true);
    await ui.finishItem(); await ui.space();
    assert.equal(add.disabled, false);
    assert.equal(add.textContent, '加入错题本');
});

test('English flashcards retry an unconfirmed save and ignore late responses after leaving the player', async () => {
    const ui = englishDictationUI();
    const field = (name) => ui.field(`english-dictation-${name}`);
    await ui.api.open(); await field('start-flashcards').fire('click');
    await ui.finishItem(); await ui.space();
    ui.state.routes[prefix + '/mistakes'] = () => ({ added_count: 0, existing_count: 0 });
    await field('flashcard-add').fire('click');
    assert.equal(field('flashcard-error').hidden, false);
    assert.match(field('flashcard-error').textContent, /重试/);
    assert.equal(field('flashcard-add').textContent, '重试加入错题本');
    const gate = deferred();
    ui.state.routes[prefix + '/mistakes'] = () => gate.promise;
    const saving = field('flashcard-add').fire('click'); await ui.flush();
    assert.equal(field('flashcard-add').disabled, true);
    assert.equal(field('flashcard-error').hidden, true);
    assert.equal(field('next').disabled, true);
    await ui.space(); await field('flashcard-add').fire('click');
    assert.equal(field('flashcard-word').textContent, 'apple');
    ui.api.leaveView(); await ui.api.open(); await field('resume').fire('click');
    await ui.space(); await ui.finishItem(); await ui.space();
    gate.resolve({ added_count: 1, existing_count: 0 }); await saving;
    assert.equal(field('flashcard-word').textContent, 'Where is my schoolbag?');
    assert.equal(field('flashcard-add').disabled, false);
    assert.equal(field('flashcard-error').textContent, '');
    assert.equal(ui.state.calls.filter((call) => call.method === 'POST' && call.url === prefix + '/mistakes').length, 2);
});

test('English flashcards keep words and sentences hidden until a distinct reveal after reading', async () => {
    const sentence = 'Where is my schoolbag?';
    const ui = englishDictationUI({ words: ['apple', 'skip me', sentence] }); await ui.api.open();
    const field = (name) => ui.field(`english-dictation-${name}`);
    assert.ok(field('lesson-title').parentElement.contains(field('start-flashcards')));
    await chooseDictationEntries(ui, ['apple', sentence]);
    await field('start-flashcards').fire('click');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'apple' });
    await ui.finishAudio();
    await ui.space();
    assert.equal(field('next').disabled, true, 'The word must finish both repetitions first');
    assert.equal(field('flashcard-word').textContent, '');
    await ui.tick(700); await ui.finishAudio();
    assert.equal(field('next').textContent, '显示原文');
    await field('next').fire('click');
    assert.equal(field('flashcard-word').textContent, 'apple');
    assert.equal(field('next').textContent, '下一张');
    assert.doesNotMatch(ui.visibleText(), /Where is my schoolbag/);
    await ui.nativeSpace(field('next'));
    assert.equal(field('flashcard-word').hidden, true);
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: sentence });
    await ui.finishItem();
    await ui.space();
    assert.equal(field('flashcard-word').textContent, sentence);
    assert.equal(field('next').textContent, '完成复习');
    assert.equal(field('flashcard-word').getAttribute('lang'), 'en');
    assert.equal(field('finish').hidden, true);
    await field('next').fire('click');
    assert.match(field('finish-label').textContent, /已复习 2 \/ 2 条/);
    assert.equal(field('finish-instruction').hidden, true);
    assert.equal(ui.state.calls.some((call) => call.method === 'PUT' || call.method === 'POST' && call.url === prefix + '/mistakes'), false);
    await field('retry-all').fire('click');
    assert.equal(field('player-title').textContent, '英语闪卡复习');
    assert.equal(field('progress').value, 0);
    assert.equal(field('flashcard-word').textContent, '');
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'apple' });
});

test('jumping back to a revealed English flashcard requires a fresh play and reveal', async () => {
    const ui = englishDictationUI(); await ui.api.open();
    const field = (name) => ui.field(`english-dictation-${name}`);
    await ui.type('english-dictation-repetitions', '1', 'change');
    await field('start-flashcards').fire('click');
    await ui.finishItem(); await ui.space();
    assert.equal(field('flashcard-word').textContent, 'apple');
    await jumpEnglish(ui, 1);
    assert.equal(field('flashcard-word').textContent, '');
    assert.equal(field('next').disabled, true);
    await ui.space();
    assert.deepEqual(ui.state.audioRequests.at(-1).body, { text: 'apple' });
    await ui.finishItem(); await ui.space();
    assert.equal(field('flashcard-word').textContent, 'apple');
    assert.equal(field('progress').value, 1, 'Reviewing the same card does not double-count it');
    await field('player-exit').fire('click');
    await field('end-run').fire('click');
    assert.equal(field('finish-title').textContent, '闪卡复习已结束');
    assert.match(field('finish-label').textContent, /已复习 1 \/ 2 条/);
});

test('English current-answer reveal pauses speech, shows only this item and requires an explicit notebook action', async () => {
    const ui = englishDictationUI({ words: ['apple', 'The second secret sentence.'] });
    await ui.api.open(); await ui.start();
    assert.equal(ui.field('english-dictation-answer').hidden, true);
    assert.equal(ui.field('english-dictation-answer-text').textContent, '');
    assert.doesNotMatch(ui.visibleText(), /apple|The second secret sentence/);
    await ui.field('english-dictation-play').fire('click');
    const audio = ui.state.currentAudio, late = audio.onended;
    await ui.field('english-dictation-answer-show').fire('click');
    assert.equal(audio.paused, true);
    assert.equal(ui.field('english-dictation-answer-text').textContent, 'apple');
    assert.match(ui.field('english-dictation-player-instruction').textContent, /空格先收起答案，留在本条/);
    assert.doesNotMatch(ui.visibleText(), /The second secret sentence/);
    late(); await ui.tick(1000);
    assert.equal(ui.state.audioPlayed.length, 1);
    assert.equal(ui.state.calls.filter((call) => call.url === prefix + '/mistakes').length, 0);
    await ui.space();
    assert.equal(ui.field('english-dictation-answer').hidden, true);
    assert.match(ui.field('english-dictation-position').textContent, /第 1 条/);
    assert.equal(ui.field('english-dictation-player-instruction').textContent, '在纸上写好后，按空格或点“下一条”。');
    assert.equal(ui.state.audioPlayed.length, 1, 'Space closes the answer without playing or skipping');
    await ui.field('english-dictation-answer-show').fire('click');
    await ui.field('english-dictation-answer-skip').fire('click');
    assert.equal(ui.field('english-dictation-answer-text').textContent, '');
    await ui.field('english-dictation-next').fire('click');
    assert.match(ui.field('english-dictation-position').textContent, /第 2 条/);
    assert.equal(ui.field('english-dictation-answer').hidden, true);
    await ui.finishItem(); await ui.field('english-dictation-next').fire('click');
    assert.match(ui.field('english-dictation-finish-label').textContent, /共 2 条，已完整听过 1 条/);
    const labels = ui.field('english-dictation-review-list').querySelectorAll('label');
    assert.match(labels[0].textContent, /已查看答案，未听完/);
    assert.equal(labels[0].querySelector('input').disabled, true);
    assert.equal(labels[1].querySelector('input').disabled, false);
});

test('English jumps stop repeat timers, wait for manual play and never count skipped entries as heard', async () => {
    const ui = englishDictationUI({ words: ['first', 'second', 'third', 'fourth'] });
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    const oldEnd = ui.state.currentAudio.onended;
    await ui.finishAudio();
    await jumpEnglish(ui, 3); oldEnd(); await ui.tick(2000);
    assert.equal(ui.state.audioPlayed.length, 1, 'The canceled repeat cannot read the old or target item');
    assert.match(ui.field('english-dictation-position').textContent, /第 3 条/);
    assert.equal(ui.field('english-dictation-progress').value, 0);
    assert.equal((await ui.space(ui.field('english-dictation-jump-index'))).defaultPrevented, false);
    await ui.field('english-dictation-play').fire('click'); await ui.finishItem();
    assert.equal(ui.field('english-dictation-progress').value, 1);
    await ui.field('english-dictation-next').fire('click');
    assert.equal(ui.state.audioRequests.at(-1).body.text, 'fourth');
    const interrupted = ui.state.currentAudio;
    await jumpEnglish(ui, 2); await ui.tick(2000); assert.equal(interrupted.paused, true);
    const requests = ui.state.audioRequests.length;
    assert.match(ui.field('english-dictation-position').textContent, /第 2 条/);
    assert.equal(ui.field('english-dictation-progress').value, 1);
    assert.equal(ui.state.audioRequests.length, requests);
    await ui.field('english-dictation-player-exit').fire('click'); await ui.field('english-dictation-end-run').fire('click');
    const labels = ui.field('english-dictation-review-list').querySelectorAll('label');
    assert.match(labels[1].textContent, /未练／已跳过/);
    assert.deepEqual(labels.map((row) => row.querySelector('input').disabled), [true, true, false, true]);
    assert.match(ui.field('english-dictation-finish-label').textContent, /已完整听过 1 条/);
});

test('a parent explicitly adds a merged current answer to every frozen source without replacing existing corrected speech', async () => {
    const phrase = 'A shared sentence.';
    const ui = englishDictationUI({ isParent: true, mistakes: [
        { lesson_id: 'default-list', words: [{ text: phrase, spoken_text: 'snapshot reading' }] },
        { lesson_id: 'custom-2', words: [{ text: phrase, spoken_text: 'snapshot reading' }] },
    ] });
    await ui.api.open(); await ui.openMistakes(); await ui.chooseMistakeLessons(['default-list', 'custom-2']);
    await ui.field('english-dictation-mistakes-start').fire('click'); await ui.field('english-dictation-answer-show').fire('click');
    ui.state.seedMistakes([{ lesson_id: 'default-list', words: [{ text: phrase, spoken_text: 'newer corrected reading' }] }]);
    const gate = deferred(); ui.state.routes[prefix + '/mistakes'] = async (call) => { await gate.promise; return ui.state.defaultReply(call); };
    const pending = ui.field('english-dictation-answer-add').fire('click'); await ui.flush();
    assert.equal(ui.field('english-dictation-jump-go').disabled, true);
    assert.equal(ui.field('english-dictation-next').disabled, true);
    assert.equal(ui.field('english-dictation-play').disabled, true);
    await ui.field('english-dictation-answer-add').fire('click'); await ui.space();
    assert.equal(ui.state.calls.filter((call) => call.url === prefix + '/mistakes').length, 1);
    gate.resolve(); await pending;
    const post = ui.state.calls.find((call) => call.url === prefix + '/mistakes');
    assert.equal(post.body.preserve_existing, true);
    assert.deepEqual(post.body.items.map((item) => item.lesson_id), ['default-list', 'custom-2']);
    assert.ok(post.body.items.every((item) => item.words[0].text === phrase && item.words[0].spoken_text === 'snapshot reading'));
    assert.equal(ui.state.mistakeGroups()[0].words[0].spoken_text, 'newer corrected reading');
    assert.equal(ui.field('english-dictation-answer-add').disabled, true);
    await ui.field('english-dictation-answer-add').fire('click');
    assert.equal(ui.state.calls.filter((call) => call.url === prefix + '/mistakes').length, 1);
    assert.equal(ui.state.calls.filter((call) => call.method === 'PUT').length, 0);
    assert.equal(ui.state.audioRequests.length, 0);
});

test('current-answer save failures keep the visible answer for retry and late acknowledgements cannot mark another item or account', async () => {
    const ui = englishDictationUI({ words: ['first private answer', 'second private answer'] });
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-answer-show').fire('click');
    ui.state.routes[prefix + '/mistakes'] = () => { throw Object.assign(new Error('暂时无法加入'), { status: 503 }); };
    await ui.field('english-dictation-answer-add').fire('click');
    assert.equal(ui.field('english-dictation-answer').hidden, false);
    assert.match(ui.field('english-dictation-answer-status').textContent, /保留.*重试/);
    const gate = deferred(); ui.state.routes[prefix + '/mistakes'] = () => gate.promise;
    const pending = ui.field('english-dictation-answer-add').fire('click'); await ui.flush();
    const request = ui.state.calls.filter((call) => call.url === prefix + '/mistakes').at(-1);
    ui.api.leaveView(); assert.equal(request.signal.aborted, true);
    await ui.api.open(); await ui.field('english-dictation-resume').fire('click');
    await jumpEnglish(ui, 2); await ui.field('english-dictation-answer-show').fire('click');
    gate.resolve({ added_count: 1, existing_count: 0 }); await pending;
    assert.equal(ui.field('english-dictation-answer-text').textContent, 'second private answer');
    assert.equal(ui.field('english-dictation-answer-add').disabled, false);
    const stale = deferred(); ui.state.routes[prefix + '/mistakes'] = () => stale.promise;
    const saving = ui.field('english-dictation-answer-add').fire('click'); await ui.flush();
    ui.api.reset(); ui.state.session = { token: 'bob-token', username: 'bob', student: 'bob', isParent: false, generation: 2 }; await ui.api.open();
    stale.resolve({ added_count: 1, existing_count: 0 }); await saving;
    assert.equal(ui.field('english-dictation-answer-text').textContent, '');
    assert.equal(ui.field('english-dictation-answer-status').textContent, '');
    assert.doesNotMatch(ui.visibleText(), /private answer/);
});

test('English jump numbers follow the shuffled round rather than the original list and invalid positions keep the current item', async () => {
    const ui = englishDictationUI({ words: ['first source item', 'second source item', 'third source item'] });
    await ui.api.open(); ui.field('english-dictation-shuffle').checked = true;
    vm.runInContext('Math.random = () => 0', ui.context);
    await ui.start(); await jumpEnglish(ui, 3);
    assert.equal(ui.state.audioRequests.length, 0);
    await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.state.audioRequests.at(-1).body.text, 'first source item');
    await jumpEnglish(ui, 0);
    assert.match(ui.field('english-dictation-position').textContent, /第 3 条/);
    assert.match(ui.field('english-dictation-message').textContent, /1～3/);
    await ui.field('english-dictation-answer-show').fire('click');
    assert.equal(ui.field('english-dictation-answer-text').textContent, 'first source item');
    await ui.field('english-dictation-play').fire('click');
    assert.equal(ui.field('english-dictation-answer').hidden, true);
    assert.equal(ui.field('english-dictation-answer-text').textContent, '');
});

test('a typed jump target survives audio status updates after focus moves to the jump button', async () => {
    const ui = englishDictationUI({ words: ['one', 'two', 'three'] });
    await ui.api.open(); await ui.start(); await ui.field('english-dictation-play').fire('click');
    ui.field('english-dictation-jump-index').focus(); await ui.type('english-dictation-jump-index', '3');
    ui.field('english-dictation-jump-go').focus();
    await ui.finishAudio(); await ui.tick(700); await ui.finishAudio();
    assert.equal(ui.field('english-dictation-jump-index').value, '3');
    await ui.field('english-dictation-jump-go').fire('click');
    assert.equal(ui.state.focused?.id, 'english-dictation-player-title');
    assert.match(ui.field('english-dictation-position').textContent, /第 3 条/);
    assert.equal(ui.state.audioRequests.length, 1, 'Jumping never autoplays the target');
    await ui.field('english-dictation-player-exit').fire('click'); await ui.start();
    assert.equal(ui.field('english-dictation-jump-index').value, '1', 'A new round starts with its own position');
});
