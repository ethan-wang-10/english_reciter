const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, 'static/js/app.js'), 'utf8');

test('spelling illustrations load when opened and reset when the word changes', () => {
    const image = {
        src: '',
        removeAttribute(name) { if (name === 'src') this.src = ''; },
        getAttribute(name) { return this[name]; },
    };
    const disclosure = { hidden: true, open: false };
    const context = vm.createContext({
        URLSearchParams,
        window: { location: { search: '' } },
        localStorage: { getItem: () => null },
        document: {
            getElementById: (id) => ({ image, disclosure })[id] || null,
            addEventListener() {},
        },
    });
    vm.runInContext(source, context);
    const first = { src: '/static/word-illustrations/' + '1'.repeat(24) + '.webp', alt: '两个人在争论' };
    const second = { src: '/static/word-illustrations/' + '2'.repeat(24) + '.webp', alt: '一把伞' };
    context.setWordIllustration('image', first, 'disclosure');
    assert.equal(disclosure.hidden, false);
    assert.equal(disclosure.open, false);
    assert.equal(image.src, '');
    disclosure.open = true;
    disclosure.ontoggle();
    assert.equal(image.src, first.src);

    context.setWordIllustration('image', second, 'disclosure');
    assert.equal(disclosure.open, false);
    assert.equal(image.src, '');
    disclosure.open = true;
    disclosure.ontoggle();
    assert.equal(image.src, second.src);
    assert.equal(image.alt, second.alt);

    context.setWordIllustration('image', null, 'disclosure');
    assert.equal(disclosure.hidden, true);
    assert.equal(image.src, '');
    assert.equal(disclosure.ontoggle, null);

    context.setWordIllustration('image', second);
    assert.equal(image.src, second.src);
    image.onerror();
    assert.equal(image.hidden, true);
});

test('parent navigation keeps word browsing and the quick form adds a private pending word', async () => {
    const inputEnglish = { value: '  look   after  ', focus() {} };
    const inputChinese = { value: ' 照顾 ' };
    const form = { hidden: true, reset() { inputEnglish.value = ''; inputChinese.value = ''; } };
    const submit = { disabled: false };
    const status = { hidden: true };
    const fields = {
        'parent-add-word-form': form,
        'parent-add-word-english': inputEnglish,
        'parent-add-word-chinese': inputChinese,
        'parent-add-word-submit': submit,
        'parent-add-word-status': status,
    };
    const pages = { review: { style: {} }, discover: { style: {} }, textbook: { style: {} } };
    const context = vm.createContext({
        URLSearchParams,
        window: { location: { search: '' } },
        localStorage: { getItem: (key) => ({ token: 'parent-token', username: 'alice_parent', session_is_parent: '1' }[key] || null) },
        document: {
            getElementById: (id) => fields[id] || null,
            querySelectorAll: (selector) => {
                const page = pages[selector.match(/data-page="([a-z]+)"/)?.[1]];
                return page ? [page] : [];
            },
            addEventListener() {},
        },
    });
    vm.runInContext(source, context);
    const calls = [];
    context.apiRequest = async (endpoint, options) => {
        calls.push({ endpoint, method: options.method, body: JSON.parse(options.body) });
        return { added: 1 };
    };
    context.loadStats = () => {};
    context.loadProgress = () => {};
    context.applyParentNavMode();
    assert.equal(form.hidden, false);
    assert.equal(pages.review.style.display, 'none');
    assert.notEqual(pages.discover.style.display, 'none');
    assert.notEqual(pages.textbook.style.display, 'none');

    const event = { preventDefault() {}, currentTarget: form };
    const pending = context.addParentPendingWord(event);
    event.currentTarget = null;
    await pending;
    assert.deepEqual(calls, [{ endpoint: '/words/import-json', method: 'POST', body: [{ english: 'look after', chinese: '照顾' }] }]);
    assert.match(status.textContent, /已加入学生的待复习/);
    assert.equal(inputEnglish.value, '');
    assert.equal(submit.disabled, false);
});

function startupUi() {
    const elements = new Map();
    class Element {
        hidden = true;
        textContent = '';
        style = {};
        classes = new Set();
        classList = {
            add: (name) => this.classes.add(name),
            remove: (name) => this.classes.delete(name),
            toggle: (name, on) => on ? this.classes.add(name) : this.classes.delete(name),
            contains: (name) => this.classes.has(name),
        };
        setAttribute() {}
    }
    const field = (id) => {
        if (!elements.has(id)) elements.set(id, new Element());
        return elements.get(id);
    };
    let resolveBootstrap;
    let idle;
    const events = [];
    const context = vm.createContext({
        URLSearchParams,
        window: {
            location: { search: '' },
            englishDictation: { open: () => events.push('dictation'), leaveView() {} },
        },
        localStorage: { getItem: (key) => ({ token: 'alice-token', username: 'alice' }[key] || null) },
        document: {
            getElementById: field,
            querySelector: () => new Element(),
            querySelectorAll: (selector) => selector === '.section'
                ? [field('review-section'), field('english-dictation-section')]
                : [],
            documentElement: new Element(),
            addEventListener() {},
        },
    });
    vm.runInContext(source, context);
    Object.assign(context, {
        apiRequest: (endpoint) => {
            assert.equal(endpoint, '/bootstrap?include_learning=0&include_gamification=0');
            return new Promise((resolve) => { resolveBootstrap = resolve; });
        },
        applyBootstrapPayload: () => events.push('bootstrap-applied'),
        applyParentNavMode() {}, startPkInvitePolling() {},
        closeDailySummaryPopover() {}, closeDesktopMoreMenu() {},
        syncDesktopMoreActive() {}, closeMobileMoreSheet() {},
        restoreActiveReviewSession: () => false,
        loadReviewList: () => { events.push('review'); context.setReviewLoading(false); },
        runWhenIdle: (callback) => { idle = callback; },
        refreshGamification: () => {
            events.push('rewards-started');
            return new Promise(() => {});
        },
        refreshPkInviteIndicator: () => events.push('pk-started'),
    });
    return {
        context, events, field,
        finishBootstrap: () => resolveBootstrap({
            plan: 'free', avatar_url: null, tts_capabilities: { piper: false }, gamification: null,
        }),
        runIdle: () => idle(),
    };
}

test('startup loads review and rewards independently after lightweight login metadata', async () => {
    const ui = startupUi();
    const opening = ui.context.showMainPage();
    assert.equal(ui.field('review-loading-status').hidden, false);
    assert.equal(ui.field('review-section').classes.has('is-loading'), true);
    ui.finishBootstrap();
    await opening;
    assert.deepEqual(ui.events, ['bootstrap-applied', 'rewards-started', 'review']);
    assert.equal(ui.field('review-loading-status').hidden, true);
    ui.runIdle();
    assert.equal(ui.events.at(-1), 'pk-started');
});

test('opening dictation during login keeps it open without requesting the review list', async () => {
    const ui = startupUi();
    const opening = ui.context.showMainPage();
    ui.context.showSection('english-dictation');
    assert.deepEqual(ui.events, ['dictation']);
    ui.finishBootstrap();
    await opening;
    assert.deepEqual(ui.events, ['dictation', 'bootstrap-applied', 'rewards-started']);
    assert.equal(ui.field('username-display').textContent, 'alice');
    assert.equal(ui.field('english-dictation-section').classes.has('active'), true);
});
