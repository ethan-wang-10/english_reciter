const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, 'static/subject.html'), 'utf8');
const source = fs.readFileSync(path.join(__dirname, 'static/js/subject-portal.js'), 'utf8');
const TOKEN = 'earthturtle_subject_token';
const USERNAME = 'earthturtle_subject_username';
const settle = () => new Promise(setImmediate);

function deferred() {
    let resolve;
    const promise = new Promise((callback) => { resolve = callback; });
    return { promise, resolve };
}

function subjectUI({ subject = 'chinese', storage = new Map(), href } = {}) {
    const elements = new Map();
    const state = { calls: [], navigations: [], storageWrites: [], windowListeners: {}, routes: {}, scrolls: [] };
    const account = { username: 'alice', email: 'alice@example.com', display_name: 'Alice', is_parent: false, child_username: '', plan: 'free' };
    state.account = account;
    state.resources = { papers: [], knowledge: [], records: [] };

    class Element {
        constructor(tagName = 'div', attributes = {}) {
            this.tagName = tagName;
            this.attributes = { ...attributes };
            this.value = attributes.value || '';
            this.hidden = Object.hasOwn(attributes, 'hidden');
            this.disabled = Object.hasOwn(attributes, 'disabled');
            this.children = [];
            this.listeners = {};
            this.dataset = {};
            this.style = { setProperty(key, value) { this[key] = value; } };
            this.ownText = '';
            for (const [name, value] of Object.entries(attributes)) {
                if (name.startsWith('data-')) this.dataset[name.slice(5)] = value;
            }
            this._classes = new Set((attributes.class || '').split(/\s+/).filter(Boolean));
            this.classList = {
                add: (name) => this.classList.toggle(name, true),
                remove: (name) => this.classList.toggle(name, false),
                toggle: (name, value) => {
                    const enabled = value === undefined ? !this._classes.has(name) : value;
                    if (enabled) this._classes.add(name); else this._classes.delete(name);
                    this.attributes.class = [...this._classes].join(' ');
                },
                contains: (name) => this._classes.has(name),
            };
        }
        set id(value) { this.attributes.id = String(value); elements.set(String(value), this); }
        get id() { return this.attributes.id || ''; }
        set className(value) { this.attributes.class = String(value); this._classes = new Set(String(value).split(/\s+/).filter(Boolean)); }
        get className() { return this.attributes.class || ''; }
        set textContent(value) { this.ownText = String(value); this.children = []; }
        get textContent() { return this.ownText + this.children.map((child) => child.textContent).join(''); }
        set innerHTML(_value) { throw new Error('Untrusted resource content must use safe DOM nodes'); }
        get innerHTML() { throw new Error('Tests should inspect the DOM nodes'); }
        get isConnected() { return root.contains(this); }
        append(...children) { children.forEach(child => this.appendChild(child)); }
        prepend(child) { this.children.unshift(child); child.parentElement = this; }
        showModal() { this.open = true; }
        close() { this.open = false; }
        scrollIntoView() {}
        appendChild(child) { this.children.push(child); child.parentElement = this; return child; }
        replaceChildren(...children) { this.children = []; this.ownText = ''; children.forEach((child) => this.appendChild(child)); }
        setAttribute(name, value) { this.attributes[name] = String(value); if (name === 'id') this.id = value; if (name === 'class') this.className = value; }
        getAttribute(name) { return this.attributes[name] ?? null; }
        removeAttribute(name) { delete this.attributes[name]; if (name === 'src') this.src = ''; if (name === 'href') this.href = ''; }
        addEventListener(name, callback) { this.listeners[name] = callback; }
        querySelectorAll(selector) {
            const tests = selector.split(',').map((value) => value.trim());
            const matches = (node) => tests.some((query) => {
                if (query.startsWith('#')) return node.id === query.slice(1);
                if (query.startsWith('.')) return (node.attributes.class || '').split(/\s+/).includes(query.slice(1));
                if (query.startsWith('[')) {
                    const attribute = query.match(/^\[([^=\]]+)(?:="([^"]*)")?\]$/);
                    return !!attribute && Object.hasOwn(node.attributes, attribute[1])
                        && (attribute[2] === undefined || node.attributes[attribute[1]] === attribute[2]);
                }
                return node.tagName === query;
            });
            return this.children.flatMap((child) => [...(matches(child) ? [child] : []), ...child.querySelectorAll(selector)]);
        }
        querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
        contains(other) { return other === this || this.children.some((child) => child.contains(other)); }
        focus() { state.focused = this; }
        reset() { this.querySelectorAll('input').forEach((node) => { node.value = ''; }); }
        async fire(name, extra = {}) {
            const result = this.listeners[name]?.({ preventDefault() {}, target: this, ...extra });
            await result;
            await settle();
            return result;
        }
    }

    const root = new Element('document');
    const stack = [root];
    const voidTags = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr']);
    for (const token of html.match(/<!--[\s\S]*?-->|<[^>]+>|[^<]+/g)) {
        if (token.startsWith('<!--') || token.startsWith('<!')) continue;
        if (token.startsWith('</')) { stack.pop(); continue; }
        if (token.startsWith('<')) {
            const tag = token.match(/^<([a-z0-9-]+)/i)?.[1].toLowerCase();
            if (!tag) continue;
            const attributes = {};
            for (const match of token.slice(tag.length + 1, -1).matchAll(/([a-zA-Z_:][\w:.-]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g)) {
                attributes[match[1]] = match[2] ?? match[3] ?? match[4] ?? '';
            }
            const node = new Element(tag, attributes);
            stack.at(-1).appendChild(node);
            if (attributes.id) elements.set(attributes.id, node);
            if (tag === 'body') state.body = node;
            if (tag === 'meta' && attributes.name === 'theme-color') state.themeColor = node;
            if (!voidTags.has(tag) && !token.endsWith('/>')) stack.push(node);
        } else {
            stack.at(-1).ownText += token.replace(/\s+/g, ' ');
        }
    }
    const origin = `https://${subject}.itorange.online`;
    const config = {
        id: subject, name: subject === 'chinese' ? '语文' : '数学', title: subject === 'chinese' ? '语文学习空间' : '数学学习空间',
        description: '按年级整理学习内容。', origin,
        subjects: [
            { id: 'chinese', name: '语文', url: 'https://chinese.itorange.online/' },
            { id: 'math', name: '数学', url: 'https://math.itorange.online/' },
        ], english_url: 'https://english.itorange.online/', auth_origin: 'https://english.itorange.online',
    };
    elements.get('subject-site-config').textContent = JSON.stringify(config);
    const location = { origin, href: href || origin + '/', assign: (url) => state.navigations.push(url) };
    const window = { addEventListener: (name, callback) => { state.windowListeners[name] = callback; }, location, scrollX: 0, scrollY: 0,
        scrollTo(position) { state.scrolls.push(position); this.scrollX = position.left; this.scrollY = position.top; } };
    function bootstrapPayload() {
        return { subject: config, account: { ...state.account }, summary: {
            paper_count: state.resources.papers.length,
            knowledge_count: state.resources.knowledge.length,
            record_count: state.resources.records.length,
        }, ...state.resources };
    }
    state.bootstrapPayload = bootstrapPayload;
    const context = vm.createContext({
        window, URL, location,
        setTimeout, clearTimeout,
        sessionStorage: (() => {
            const values = new Map();
            return { getItem: (key) => values.get(key) || null, setItem: (key, value) => values.set(key, value), removeItem: (key) => values.delete(key) };
        })(),
        history: { replaceState(_state, _unused, value) { location.href = new URL(value, origin).href; state.replacedUrl = value; } },
        document: {
            body: state.body, title: '',
            getElementById: (id) => elements.get(id),
            createElement: (tagName) => new Element(tagName),
            createElementNS: (_ns, tagName) => new Element(tagName),
            createTextNode(value) { const node = new Element('#text'); node.textContent = value; return node; },
            querySelectorAll: (selector) => root.querySelectorAll(selector),
            querySelector: (selector) => selector === 'meta[name="theme-color"]' ? state.themeColor : root.querySelector(selector),
        },
        localStorage: {
            getItem: (key) => storage.get(key) || null,
            setItem(key, value) { state.storageWrites.push({ key, value }); storage.set(key, value); },
            removeItem(key) { state.storageWrites.push({ key, value: null }); storage.delete(key); },
        },
        fetch: async (url, options = {}) => {
            const call = { url, method: options.method || 'GET', headers: options.headers || {}, body: options.body ? JSON.parse(options.body) : undefined };
            state.calls.push(call);
            let response;
            if (state.routes[url]) response = await state.routes[url](call);
            else if (url === '/api/auth/login' || url === '/api/auth/register') {
                state.account = { ...state.account, username: call.body.username };
                response = { data: { access_token: `${call.body.username}-token`, username: call.body.username } };
            } else if (url.endsWith('/bootstrap')) response = { data: bootstrapPayload() };
            else if (url === '/api/auth/logout') response = { data: { message: '已退出登录' } };
            else if (url === '/api/auth/forgot-password') response = { data: { message: '如果邮箱已绑定，邮件将发送。' } };
            else if (url === '/api/auth/reset-password') response = { data: { message: '密码已重置' } };
            else {
                const section = url.split('/').at(-1);
                if (!Object.hasOwn(state.resources, section)) throw new Error(`Unexpected request: ${url}`);
                response = { data: { items: state.resources[section], count: state.resources[section].length } };
            }
            const status = response.status || 200;
            return { status, ok: status >= 200 && status < 300, json: async () => response.data || {} };
        },
    });
    if (subject === 'math') {
        for (const part of ['math-journey-levels', 'math-journey-boards', 'math-journey']) {
            vm.runInContext(fs.readFileSync(path.join(__dirname, 'static/js', part + '.js'), 'utf8'), context);
        }
    }
    vm.runInContext(source, context);
    return {
        state, context, storage, api: window.subjectPortal, config,
        field: (id) => elements.get(id),
        async flush() { await settle(); await settle(); },
        async login(name = 'alice') {
            elements.get('login-username').value = name;
            elements.get('login-password').value = 'existing-password';
            await elements.get('login-form').fire('submit');
        },
    };
}

const mathPoints = JSON.parse(fs.readFileSync(path.join(__dirname, 'subject_content/math/catalog.json'))).knowledge;
async function journeyUI({ storage = new Map(), parent = false } = {}) {
    const ui = subjectUI({ subject: 'math', storage });
    ui.state.account.is_parent = parent;
    ui.state.resources.knowledge = [...mathPoints, { ...mathPoints[0], id: 'unrelated' }];
    await ui.login(parent ? 'alice_parent' : 'alice');
    await ui.field('knowledge-tab').fire('click');
    const list = ui.field('knowledge-list');
    const dialog = ui.field('math-journey');
    const query = selector => dialog.querySelector(selector);
    const click = selector => query(selector).fire('click');
    const enter = i => list.querySelectorAll('.mj-entry')[i].fire('click');
    const submit = () => query('form').fire('submit');
    return { ...ui, dialog, list, enter, query, click, submit };
}

test('math journey sits beside reading, keeps the list, shares checkpoints only within the signed-in user', async () => {
    const { state, context, storage, list, dialog, enter, click, query, submit, field, api } = await journeyUI();
    assert.equal(list.querySelectorAll('.mj-entry').length, 2);
    const first = list.children[0];
    const read = first.querySelector('.resource-read');
    const play = first.querySelector('.mj-entry');
    const actions = read.parentElement.children;
    assert.equal(actions[actions.indexOf(read) + 1], play);
    assert.match(play.textContent, /知识点学习/);
    first.querySelector('details').open = true;
    context.window.scrollY = 347;
    const count = state.calls.length;
    await enter(0);
    assert.equal(dialog.open, true);
    assert.equal(dialog.querySelectorAll('.mj-stop').length, 6);
    await click('.mj-stop');
    await submit();
    assert.match(query('.mj-again').textContent, /还差/);
    await submit();
    assert.equal(query('.mj-example').hidden, false);
    assert.equal(storage.has('earthturtle:math:grade4:term1:journey-v1:alice:split'), false);
    const slider = query('input');
    slider.value = '10';
    await slider.fire('input');
    await submit();
    assert.match(query('.mj-good').textContent, /4×10/);
    await dialog.fire('cancel');
    assert.equal(dialog.open, false);
    assert.equal(state.focused, play);
    assert.equal(context.window.scrollY, 347);
    assert.equal(first.querySelector('details').open, true);
    await enter(1);
    assert.equal(dialog.querySelectorAll('.mj-stop').length, 10);
    await click('.mj-stop');
    assert.match(query('.mj-phase').textContent, /2 \/ 3/);
    const review = query('.mj-revisit');
    review.open = true;
    await review.fire('toggle');
    const experiment = review.querySelector('input');
    assert.equal(Number(experiment.value), 10);
    experiment.value = '7';
    await experiment.fire('input');
    await submit();
    assert.match(query('.mj-again').textContent, /先选/);
    assert.equal(query('.mj-tally').textContent.trim(), '0 / 10');
    assert.equal(state.calls.length, count);
    await api.acceptSession({ username: 'next', access_token: 'next-token' });
    assert.equal(dialog.open, false);
    assert.equal(dialog.textContent, '');
    await field('subject-logout').fire('click');
    const parent = await journeyUI({ storage, parent: true });
    await parent.enter(0);
    await parent.click('.mj-stop');
    assert.match(parent.query('.mj-phase').textContent, /1 \/ 3/);
    await parent.field('subject-logout').fire('click');
    const resumed = await journeyUI({ storage });
    await resumed.enter(0);
    await resumed.click('.mj-stop');
    assert.match(resumed.query('.mj-phase').textContent, /2 \/ 3/);
    resumed.api.showSection('papers');
    assert.equal(resumed.dialog.open, false);
});

test('a corrupt or blocked browser store does not prevent play or grant progress', async () => {
    const key = 'earthturtle:math:grade4:term1:journey-v1:alice:split';
    const ui = await journeyUI({ storage: new Map([[key, '{"part":8,"wins":-3}']]) });
    await ui.enter(0);
    assert.equal(ui.query('.mj-stop').dataset.state, 'new');
    ui.context.localStorage.setItem = () => { throw new Error('QuotaExceededError'); };
    await ui.click('.mj-stop');
    ui.query('input').value = 10;
    await ui.query('input').fire('input');
    await ui.submit();
    await ui.click('.mj-header-action');
    assert.match(ui.query('.mj-launch').textContent, /本次/);
    await ui.click('.mj-stop');
    assert.match(ui.query('.mj-phase').textContent, /2 \/ 3/);
});

test('unrelated subjects do not get a math game even if knowledge ids match', async () => {
    const ui = subjectUI({ subject: 'chinese' });
    ui.state.resources.knowledge = [{ ...mathPoints[0], pdf_url: '/static/subject-content/chinese/points.pdf' }];
    await ui.login();
    await ui.field('knowledge-tab').fire('click');
    assert.ok(ui.field('knowledge-list').querySelector('.resource-read'));
    assert.equal(ui.field('knowledge-list').querySelector('.mj-entry'), null);
});

test('both routes, every construction and every transfer problem work across three voyages', async () => {
    const { dialog, enter, click, query, submit, state } = await journeyUI();
    const callsBefore = state.calls.length;
    const directions = ['北','东北','东','东南','南','西南','西','西北'];
    const valid = async () => {
        await submit();
        assert.ok(query('.mj-good'), query('#mj-prompt').textContent + ' ' + query('.mj-feedback').textContent);
    };
    const solutions = v => {
        const amount = [360508, 476050, 585000][v];
        const group = [4,5,6][v];
        const beds = [250,300,350][v] * 6;
        return {
            split: [10, '右边还有', (24 + 12 * v) * 100],
            sail: [['东北 东','西北 西','东南 北'][v], ['西南方','东南方','西北方'][v], ['东','北','南'][v]],
            pack: [5, '不用，岸上', [5 + v, 3]],
            round: [[495000,995000,395000][v], '≈ ' + [50,100,40][v] + ' 万', [amount, Math.round(amount / 10000)]],
            teams: [group, '减少 1 人', group],
            harbor: [10, Math.ceil(13 * group / 10), [30,40,50][v], '西南'],
            water: [[2350,2600,2150][v], '8 杯', [965,920,795][v]],
            flags: [2 + v, '布条还是', [5 - v, (5 - v) * 2, 20]],
            angle: [115 - 10 * v, '一样大', 90 - (28 + 11 * v)],
            market: [6 + v, '不能，', 5 + v],
            beacon: [3 + v, beds, 115 - 10 * v],
        };
    };
    for (let v = 0; v < 3; v++) {
        for (const [key, answers] of Object.entries(solutions(v))) {
            const mid = ['split', 'sail', 'pack', 'round', 'teams', 'harbor'].includes(key);
            await enter(mid ? 0 : 1);
            const stop = dialog.querySelectorAll('.mj-stop').find(button => button.dataset.stop === key);
            await stop.fire('click');
            for (const [idx, solution] of answers.entries()) {
                const board = query('fieldset');
                const kind = board.className.split(' ').at(-1);
                await submit();
                assert.ok(query('.mj-again'), key + ' cannot pass untouched');
                switch (kind) {
                    case 'mj-split': case 'mj-angle': case 'mj-round':
                        query('input').value = solution;
                        await query('input').fire('input');
                        break;
                    case 'mj-sail':
                        for (const name of solution.split(' ')) {
                            const btn = board.querySelectorAll('button').find(b => Number(b.dataset.direction) === directions.indexOf(name));
                            assert.equal(btn.disabled, false);
                            await btn.fire('click');
                        }
                        break;
                    case 'mj-pack': case 'mj-teams':
                        for (let k = kind === 'mj-pack' ? 2 : 0; k < solution; k++) {
                            await query('.mj-controls').children.at(-1).fire('click');
                            if (kind === 'mj-teams' && k + 2 === solution) {
                                await submit();
                                assert.match(query('.mj-again').textContent, /相等/);
                            }
                        }
                        break;
                    case 'mj-water': {
                        let water = solution;
                        for (const [i, ml] of [1000, 250, 50].entries()) {
                            while (water >= ml) {
                                await query('.mj-cups').children[i].children[2].fire('click');
                                water -= ml;
                            }
                        }
                        break;
                    }
                    case 'mj-flags': case 'mj-market':
                        for (let i = 0; i < solution; i++) await board.querySelector('[aria-pressed="false"]').fire('click');
                        break;
                    case 'mj-choose': {
                        const options = board.querySelectorAll('.mj-choice');
                        const correct = options.filter(item => item.textContent.includes(solution));
                        assert.equal(correct.length, 1, key + ' ' + solution);
                        for (const option of options.filter(item => item !== correct[0])) {
                            await option.fire('click');
                            await submit();
                            assert.ok(query('.mj-again'), key + ' ' + option.textContent);
                        }
                        await correct[0].fire('click');
                        break;
                    }
                    case 'mj-solve': {
                        const inputs = board.querySelectorAll('input');
                        assert.equal(inputs.length, [solution].flat().length);
                        inputs.forEach((item, i) => { item.value = String([solution].flat()[i]); });
                        if (key === 'flags') {
                            inputs[2].value = '0';
                            await submit();
                            assert.match(query('.mj-again').textContent, /分母/);
                            inputs[2].value = '２０';
                        }
                        break;
                    }
                    default: assert.fail(kind);
                }
                await valid();
                if (idx < answers.length - 1) await click('.mj-primary');
            }
            await click('.mj-header-action');
            assert.equal(dialog.querySelectorAll('.mj-stop').find(b => b.dataset.stop === key).dataset.state, 'won');
            await dialog.fire('cancel');
        }
        await enter(1);
        assert.match(query('.mj-tally').textContent, /10 \/ 10/);
        await dialog.fire('cancel');
    }
    assert.equal(state.calls.length, callsBefore, 'Journey must not post to practice or records');
});

function descendant(node, tagName) { return node.querySelectorAll(tagName); }

test('paper PDF opens in a reader and returns to the unchanged filtered list, scroll position and trigger', async () => {
    const ui = subjectUI({ subject: 'math' });
    const pdf = '/static/subject-content/math/期中考卷.pdf';
    ui.state.resources.papers = [
        { id: 'math-midterm', title: '四年级期中考卷', grade: 4, term: 1, exam_kind: 'midterm', pdf_url: pdf },
        { id: 'math-final', title: '四年级期末考卷', grade: 4, term: 1, exam_kind: 'final', pdf_url: '/static/subject-content/math/final.pdf' },
    ];
    await ui.login();
    ui.field('paper-grade-filter').value = '4'; ui.field('paper-term-filter').value = '1'; ui.field('paper-phase-filter').value = 'midterm';
    await ui.field('paper-phase-filter').fire('change');
    const list = ui.field('papers-list'), originalCard = list.children[0];
    assert.equal(list.children.length, 1);
    const read = originalCard.querySelector('.resource-read'), download = originalCard.querySelector('.resource-download');
    assert.equal(download.href, '/api/subjects/math/materials/papers/math-midterm/download');
    assert.equal(download.getAttribute('download'), '');
    ui.context.window.scrollX = 7; ui.context.window.scrollY = 640;
    await read.fire('click');
    assert.equal(ui.field('subject-resource-reader').hidden, false);
    assert.equal(ui.field('subject-resource-reader').getAttribute('role'), 'dialog');
    assert.equal(ui.field('resource-reader-title').textContent, '四年级期中考卷');
    assert.match(ui.field('resource-reader-back').textContent, /返回考卷列表/);
    assert.equal(ui.field('resource-reader-frame').src, new URL(pdf, ui.config.origin).href);
    assert.match(ui.field('resource-reader-frame').title, /四年级期中考卷/);
    assert.equal(ui.field('resource-reader-download').href, download.href);
    assert.equal(ui.field('resource-reader-frame').hidden, false);
    assert.equal(ui.field('resource-reader-content').hidden, true);
    ui.field('resource-reader-frame').onerror();
    assert.match(ui.field('resource-reader-status').textContent, /预览未能打开/);
    assert.equal(ui.field('resource-reader-open').target, '_blank');
    assert.equal(ui.field('resource-reader-open').rel, 'noopener noreferrer');
    assert.match(ui.field('subject-resource-reader').textContent, /下载后打印/);
    assert.equal(ui.state.focused, ui.field('resource-reader-back'));
    assert.equal(ui.context.document.querySelector('.site-shell').getAttribute('inert'), '');
    assert.deepEqual(ui.state.navigations, []);
    await ui.field('resource-reader-back').fire('click');
    assert.equal(ui.field('subject-resource-reader').hidden, true);
    assert.equal(ui.field('resource-reader-frame').src, '');
    assert.equal(list.children[0], originalCard, 'Reader return must not reload or reset the list');
    assert.equal(ui.field('paper-phase-filter').value, 'midterm');
    assert.equal(ui.field('paper-grade-filter').value, '4');
    assert.equal(ui.field('paper-term-filter').value, '1');
    assert.equal(ui.state.focused, read);
    assert.deepEqual(JSON.parse(JSON.stringify(ui.state.scrolls.at(-1))), { left: 7, top: 640, behavior: 'instant' });
    assert.equal(ui.context.document.querySelector('.site-shell').getAttribute('inert'), null);
});

test('knowledge reading supports Escape, focus boundaries and a visible fallback without resetting the parent account', async () => {
    const ui = subjectUI();
    ui.state.account = { ...ui.state.account, username: 'alice_parent', is_parent: true, child_username: 'alice' };
    ui.state.resources.knowledge = [{ id: 'chinese-points', title: '<img>阅读知识点', pdf_url: '/static/subject-content/chinese/points.pdf',
        sections: [{ title: '阅读方法', items: ['先读题，再找依据。', '<script>文本形式的知识点</script>'] }] }];
    await ui.login('alice_parent'); await ui.field('knowledge-tab').fire('click');
    const read = ui.field('knowledge-list').querySelector('.resource-read');
    assert.equal(ui.field('knowledge-list').querySelector('.resource-download').href, '/api/subjects/chinese/materials/knowledge/chinese-points/download');
    await read.fire('click');
    assert.equal(ui.field('resource-reader-title').textContent, '<img>阅读知识点');
    assert.match(ui.field('resource-reader-back').textContent, /返回知识点列表/);
    assert.equal(ui.field('resource-reader-frame').hidden, true);
    assert.equal(ui.field('resource-reader-frame').src || '', '');
    assert.equal(ui.field('resource-reader-content').hidden, false);
    assert.match(ui.field('resource-reader-content').textContent, /阅读方法.*先读题，再找依据/);
    assert.match(ui.field('resource-reader-content').textContent, /<script>文本形式的知识点<\/script>/);
    assert.equal(ui.field('resource-reader-content').querySelectorAll('script').length, 0);
    assert.match(ui.field('resource-reader-status').textContent, /全部知识点/);
    assert.equal(ui.field('resource-reader-back').hidden, false);
    assert.equal(ui.field('resource-reader-download').hidden, false);
    let prevented = false;
    ui.state.windowListeners.keydown({ key: 'Tab', target: ui.field('resource-reader-back'), shiftKey: true, preventDefault() { prevented = true; } });
    assert.equal(prevented, true); assert.equal(ui.state.focused, ui.field('resource-reader-content'));
    ui.state.windowListeners.keydown({ key: 'Tab', target: ui.field('resource-reader-content'), shiftKey: false, preventDefault() {} });
    assert.equal(ui.state.focused, ui.field('resource-reader-back'));
    ui.state.windowListeners.keydown({ key: 'Escape', target: ui.field('resource-reader-back'), preventDefault() {} });
    assert.equal(ui.field('subject-resource-reader').hidden, true);
    assert.equal(ui.field('resource-reader-content').hidden, true);
    assert.equal(ui.field('resource-reader-content').textContent, '');
    assert.equal(ui.state.focused, read);
    assert.equal(ui.field('knowledge-panel').hidden, false);
    assert.equal(ui.api.getSession().account.is_parent, true);
});

test('navigation, logout and account replacement unload the PDF and ignore stale iframe callbacks', async () => {
    const ui = subjectUI({ subject: 'math' });
    ui.state.resources.papers = [{ id: 'paper-one', title: '旧账号考卷', pdf_url: '/static/subject-content/math/one.pdf' }];
    await ui.login(); await ui.field('papers-list').querySelector('.resource-read').fire('click');
    const oldLoad = ui.field('resource-reader-frame').onload;
    await ui.field('account-tab').fire('click');
    assert.equal(ui.field('subject-resource-reader').hidden, true); assert.equal(ui.field('resource-reader-frame').src, '');
    oldLoad(); assert.equal(ui.field('resource-reader-status').textContent, '');
    await ui.field('papers-tab').fire('click'); await ui.field('papers-list').querySelector('.resource-read').fire('click');
    const previousError = ui.field('resource-reader-frame').onerror;
    await ui.field('subject-logout').fire('click');
    assert.equal(ui.field('subject-resource-reader').hidden, true);
    assert.equal(ui.field('resource-reader-frame').src, '');
    assert.equal(ui.field('resource-reader-title').textContent, '');
    assert.equal(ui.field('resource-reader-download').href, '');
    assert.equal(ui.field('resource-reader-open').href, '');
    previousError(); assert.equal(ui.field('resource-reader-status').textContent, '');
    assert.equal(ui.context.document.querySelector('.site-shell').getAttribute('inert'), null);
    await ui.login(); await ui.field('papers-list').querySelector('.resource-read').fire('click');
    ui.state.resources.papers = [];
    await ui.api.acceptSession({ access_token: 'bob-token', username: 'bob' });
    assert.equal(ui.field('subject-resource-reader').hidden, true);
    assert.equal(ui.field('resource-reader-frame').src, '');
});

test('only same-subject static PDFs receive reading controls and downloads require a valid catalog PDF and identifier', async () => {
    const ui = subjectUI({ subject: 'math' });
    const bad = [
        'javascript:alert(1)', 'data:application/pdf;base64,AA==', 'https://evil.test/one.pdf',
        '//evil.test/static/subject-content/math/one.pdf', '/api/auth/logout.pdf', '/static/subject-content/chinese/one.pdf',
        '/static/subject-content/math/one.html', '/static/subject-content/math/one.pdf?token=secret',
        '/static/subject-content/math/one.pdf#unsafe', '/static/subject-content/math/../math/one.pdf',
        '/static/subject-content/math/%2e%2e/math/one.pdf', '/static/subject-content/math/one%0a.pdf',
        '/static/subject-content/math/one%252f.pdf', '/static/subject-content/math\\one.pdf',
        'https://user:password@math.itorange.online/static/subject-content/math/one.pdf',
    ];
    ui.state.resources.papers = bad.map((pdf_url, index) => ({ id: `unsafe-${index}`, title: '历史不安全链接', pdf_url }));
    ui.state.resources.papers.push({ id: 'url-only', title: '历史 PDF', url: '/static/subject-content/math/legacy.pdf' });
    ui.state.resources.papers.push({ id: '../not-a-catalog-id', title: '不合法编号', pdf_url: '/static/subject-content/math/id.pdf' });
    await ui.login();
    const cards = ui.field('papers-list').children;
    for (const card of cards.slice(0, bad.length)) {
        assert.equal(card.querySelectorAll('.resource-read').length, 0);
        assert.equal(card.querySelectorAll('a').length, 0);
    }
    const historical = cards[bad.length];
    assert.equal(historical.querySelectorAll('.resource-read').length, 1);
    assert.equal(historical.querySelectorAll('.resource-download').length, 0, 'Legacy URL alone is not a downloadable catalog PDF');
    await historical.querySelector('.resource-read').fire('click');
    assert.equal(ui.field('resource-reader-download').hidden, true);
    await ui.field('resource-reader-back').fire('click');
    assert.equal(cards.at(-1).querySelectorAll('.resource-download').length, 0, 'Invalid IDs cannot form download routes');
    assert.deepEqual(ui.state.navigations, []);
});

test('existing account logs into the subject workspace without initializing English learning data', async () => {
    const storage = new Map([['token', 'legacy-english-token'], ['username', 'english-user']]);
    const ui = subjectUI({ storage });
    await ui.login();
    assert.deepEqual(ui.state.calls.map((call) => call.url), ['/api/auth/login', '/api/subjects/chinese/bootstrap']);
    assert.deepEqual(ui.state.calls[0].body, { username: 'alice', password: 'existing-password' });
    assert.equal(ui.state.calls[1].headers.Authorization, 'Bearer alice-token');
    assert.equal(ui.field('auth-view').hidden, true, ui.field('auth-error').textContent);
    assert.equal(ui.field('learning-view').hidden, false);
    assert.equal(ui.storage.get(TOKEN), 'alice-token');
    assert.equal(ui.storage.get(USERNAME), 'alice');
    assert.equal(ui.storage.get('token'), 'legacy-english-token');
    assert.equal(ui.storage.get('username'), 'english-user');
    for (const section of ['papers', 'knowledge', 'records']) {
        assert.equal(ui.field(`${section}-list`).children.length, 0);
        assert.equal(ui.field(`${section}-empty`).hidden, false);
    }
    assert.equal(ui.field('paper-count').textContent, '0');
    assert.equal(ui.field('account-username').textContent, 'alice');
});

for (const subject of ['chinese', 'math']) {
    test(`a persisted subject session restores ${subject} using only that subject's bootstrap`, async () => {
        const ui = subjectUI({ subject, storage: new Map([[TOKEN, 'alice-token'], [USERNAME, 'alice']]) });
        await ui.flush();
        assert.deepEqual(ui.state.calls.map((call) => call.url), [`/api/subjects/${subject}/bootstrap`]);
        assert.equal(ui.field('learning-view').hidden, false, ui.field('auth-error').textContent);
        assert.equal(ui.context.document.body.dataset.subject, subject);
        assert.equal(ui.api.getSession().username, 'alice');
    });
}

test('invalid login stays on the form and can be retried with the same account', async () => {
    const ui = subjectUI();
    ui.state.routes['/api/auth/login'] = () => ({ status: 401, data: { error: '用户名或密码错误' } });
    await ui.login();
    assert.equal(ui.field('auth-view').hidden, false);
    assert.equal(ui.field('learning-view').hidden, true);
    assert.match(ui.field('auth-error').textContent, /用户名或密码错误/);
    assert.equal(ui.field('login-username').value, 'alice');
    assert.equal(ui.field('login-password').disabled, false);
    delete ui.state.routes['/api/auth/login'];
    await ui.login();
    assert.equal(ui.field('learning-view').hidden, false);
    assert.equal(ui.state.calls.filter((call) => call.url.endsWith('/bootstrap')).length, 1);
});

test('a temporary bootstrap network error preserves the token and allows an explicit retry', async () => {
    const ui = subjectUI();
    ui.state.routes['/api/subjects/chinese/bootstrap'] = () => { throw new Error('网络暂不可用'); };
    await ui.login();
    assert.match(ui.field('auth-error').textContent, /网络暂不可用/);
    assert.equal(ui.field('login-password').disabled, false);
    assert.equal(ui.storage.get(TOKEN), 'alice-token');
    delete ui.state.routes['/api/subjects/chinese/bootstrap'];
    await ui.api.refresh();
    assert.equal(ui.field('learning-view').hidden, false);
    assert.equal(ui.state.calls.filter((call) => call.url === '/api/auth/login').length, 1);
});

test('an expired authenticated request clears private content and both subject storage keys', async () => {
    const ui = subjectUI();
    ui.state.resources.records = [{ paper_title: 'Alice 私有成绩', score: 88 }];
    await ui.login();
    assert.equal(ui.field('records-list').children.length, 1);
    ui.state.routes['/api/subjects/chinese/records'] = () => ({ status: 401, data: { error: '会话过期' } });
    await ui.field('records-tab').fire('click');
    assert.equal(ui.field('learning-view').hidden, true);
    assert.equal(ui.field('auth-view').hidden, false);
    assert.equal(ui.field('records-list').children.length, 0);
    assert.equal(ui.field('account-username').textContent, '—');
    assert.equal(ui.storage.has(TOKEN), false);
    assert.equal(ui.storage.has(USERNAME), false);
    assert.equal(ui.api.getSession().account, null);
});

test('logout ignores a pending bootstrap response instead of restoring the previous account', async () => {
    const ui = subjectUI();
    await ui.login();
    const pending = deferred();
    ui.state.routes['/api/subjects/chinese/bootstrap'] = () => pending.promise;
    const refreshing = ui.api.refresh();
    await ui.field('subject-logout').fire('click');
    pending.resolve({ data: { ...ui.state.bootstrapPayload(), records: [{ paper_title: '旧成绩', score: 100 }] } });
    await refreshing;
    assert.equal(ui.field('learning-view').hidden, true);
    assert.equal(ui.field('auth-view').hidden, false);
    assert.equal(ui.field('records-list').children.length, 0);
    assert.equal(ui.field('header-username').textContent, '');
    assert.equal(ui.api.getSession().token, '');
    assert.equal(ui.state.calls.find((call) => call.url === '/api/auth/logout').headers.Authorization, 'Bearer alice-token');
});

test('logout also invalidates an unfinished login response', async () => {
    const ui = subjectUI();
    const pending = deferred();
    ui.state.routes['/api/auth/login'] = () => pending.promise;
    const loggingIn = ui.login();
    await settle();
    await ui.field('subject-logout').fire('click');
    pending.resolve({ data: { access_token: 'late-token', username: 'alice' } });
    await loggingIn;
    assert.equal(ui.api.getSession().token, '');
    assert.equal(ui.field('learning-view').hidden, true);
    assert.equal(ui.state.calls.some((call) => call.url.endsWith('/bootstrap')), false);
});

test('switching accounts ignores a late record response for the previous account', async () => {
    const ui = subjectUI();
    await ui.login();
    const pending = deferred();
    ui.state.routes['/api/subjects/chinese/records'] = () => pending.promise;
    await ui.field('records-tab').fire('click');
    ui.state.account = { ...ui.state.account, username: 'bob', display_name: 'Bob' };
    await ui.api.acceptSession({ access_token: 'bob-token', username: 'bob' });
    pending.resolve({ data: { items: [{ paper_title: 'Alice 私有成绩', score: 100 }] } });
    await ui.flush();
    assert.equal(ui.api.getSession().username, 'bob');
    assert.equal(ui.field('header-username').textContent, 'Bob');
    assert.equal(ui.field('records-list').children.length, 0);
});

test('subject switching dispatches the target ID to SSO without putting a bearer token in a URL', async () => {
    const ui = subjectUI();
    await ui.login();
    const switched = [];
    ui.context.window.subjectSSO = { navigate: async (...args) => switched.push(args) };
    await ui.api.switchSubject({ id: 'math', name: '数学', url: 'https://math.itorange.online/' });
    assert.equal(switched.length, 1);
    assert.equal(switched[0][0], 'math');
    assert.equal(switched[0][1].token, 'alice-token');
    assert.deepEqual(ui.state.navigations, []);
    assert.equal(ui.state.calls.some((call) => call.url.includes('alice-token')), false);
    await ui.api.switchSubject({ id: 'chinese', name: '语文', url: ui.config.origin });
    assert.equal(switched.length, 1);
});

test('paper filtering uses exam_kind together with grade and term', async () => {
    const ui = subjectUI();
    ui.state.resources.papers = [
        { id: 'a', title: '四上期中', grade: 4, term: 1, exam_kind: 'midterm', phase: 'final' },
        { id: 'b', title: '五上期中', grade: 5, term: 1, exam_kind: 'midterm' },
        { id: 'c', title: '四下期末', grade: 4, term: 2, exam_kind: 'final' },
    ];
    await ui.login();
    assert.equal(ui.field('papers-list').children.length, 3);
    ui.field('paper-phase-filter').value = 'midterm';
    await ui.field('paper-phase-filter').fire('change');
    assert.equal(ui.field('papers-list').children.length, 2);
    ui.field('paper-grade-filter').value = '4';
    ui.field('paper-term-filter').value = '1';
    await ui.field('paper-grade-filter').fire('change');
    assert.equal(ui.field('papers-list').children.length, 1);
    assert.equal(descendant(ui.field('papers-list').children[0], 'h3')[0].textContent, '四上期中');
    assert.match(ui.field('papers-list').children[0].textContent, /期中/);
});

test('knowledge sections and record titles render as safe text and reflect the parent account', async () => {
    const ui = subjectUI();
    ui.state.account = { ...ui.state.account, username: 'alice_parent', display_name: '家长', is_parent: true, child_username: 'alice' };
    const unsafe = '<img src=x onerror=alert(1)>';
    ui.state.resources.knowledge = [{ title: '单元知识', sections: [{ title: unsafe, items: ['<script>alert(1)</script>', '正常知识点'] }], url: 'javascript:alert(1)' }];
    ui.state.resources.records = [{ paper_title: '四年级单元自测', score: 87.5, submitted_at: '2026-11-13' }];
    await ui.login('alice_parent');
    await ui.field('knowledge-tab').fire('click');
    const knowledge = ui.field('knowledge-list').children[0];
    assert.equal(descendant(knowledge, 'details').length, 1);
    assert.equal(descendant(knowledge, 'h4')[0].textContent, unsafe);
    assert.equal(descendant(knowledge, 'li')[0].textContent, '<script>alert(1)</script>');
    assert.equal(descendant(knowledge, 'a').length, 0);
    assert.equal(descendant(knowledge, 'img').length, 0);
    await ui.field('records-tab').fire('click');
    const record = ui.field('records-list').children[0];
    assert.equal(descendant(record, 'h3')[0].textContent, '四年级单元自测');
    assert.match(record.textContent, /87\.5 分/);
    assert.match(ui.field('records-description').textContent, /alice/);
    assert.equal(ui.field('account-child').textContent, 'alice');
});

test('registration validates matching passwords, sends the invite, and removes invite data from the page URL', async () => {
    const ui = subjectUI({ href: 'https://chinese.itorange.online/?invite=one-time-invite&from=math' });
    assert.equal(ui.field('register-form').hidden, false);
    assert.equal(ui.field('register-invite').value, 'one-time-invite');
    assert.equal(ui.state.replacedUrl, '/?from=math');
    ui.field('register-username').value = 'new_student';
    ui.field('register-email').value = 'student@example.com';
    ui.field('register-password').value = 'secure-password';
    ui.field('register-password-confirm').value = 'other-password';
    await ui.field('register-form').fire('submit');
    assert.equal(ui.state.calls.length, 0);
    assert.match(ui.field('auth-error').textContent, /不一致/);
    ui.field('register-password-confirm').value = 'secure-password';
    await ui.field('register-form').fire('submit');
    assert.deepEqual(ui.state.calls[0].body, { username: 'new_student', password: 'secure-password', email: 'student@example.com', invite_code: 'one-time-invite' });
    assert.equal(ui.field('learning-view').hidden, false);
});

test('a reset link strips its token from navigation and submits it only to the shared reset endpoint', async () => {
    const ui = subjectUI({ href: 'https://chinese.itorange.online/?reset_token=one-time-reset&from=email' });
    assert.equal(ui.field('reset-form').hidden, false);
    assert.equal(ui.state.replacedUrl, '/?from=email');
    ui.field('reset-password').value = 'new-password';
    ui.field('reset-password-confirm').value = 'new-password';
    await ui.field('reset-form').fire('submit');
    assert.equal(ui.state.calls.length, 1);
    assert.equal(ui.state.calls[0].url, '/api/auth/reset-password');
    assert.deepEqual(ui.state.calls[0].body, { token: 'one-time-reset', password: 'new-password', password_confirm: 'new-password' });
    assert.equal(ui.field('login-form').hidden, false);
    assert.equal(ui.field('reset-password').value, '');
});

test('a token change from another tab restores that account without writing the token back to storage', async () => {
    const ui = subjectUI();
    await ui.login();
    const tokenWrites = ui.state.storageWrites.filter((entry) => entry.key === TOKEN).length;
    ui.storage.set(TOKEN, 'bob-token');
    ui.storage.set(USERNAME, 'bob');
    ui.state.account = { ...ui.state.account, username: 'bob', display_name: 'Bob' };
    ui.state.windowListeners.storage({ key: TOKEN, newValue: 'bob-token' });
    await ui.flush();
    assert.equal(ui.api.getSession().username, 'bob');
    assert.equal(ui.field('header-username').textContent, 'Bob');
    assert.equal(ui.storage.get(TOKEN), 'bob-token');
    assert.equal(ui.state.storageWrites.filter((entry) => entry.key === TOKEN).length, tokenWrites);
    ui.storage.clear();
    ui.state.windowListeners.storage({ key: null });
    assert.equal(ui.field('learning-view').hidden, true);
    assert.equal(ui.api.getSession().token, '');
});

const practiceSource = fs.readFileSync(path.join(__dirname, 'static/js/subject-practice.js'), 'utf8');
const mathCatalog = JSON.parse(fs.readFileSync(path.join(__dirname, 'subject_content/math/catalog.json'), 'utf8'));
const mathPaper = JSON.parse(fs.readFileSync(path.join(__dirname, `subject_content/math/papers/${mathCatalog.papers[0].id}.json`), 'utf8'));
const unitPaper = JSON.parse(fs.readFileSync(path.join(__dirname, 'subject_content/math/papers/math-shanghai-grade4-term1-units4-7-2026.json'), 'utf8'));
const copy = (value) => JSON.parse(JSON.stringify(value));

function practiceUI({ pending = false, parent = false, paper = mathPaper } = {}) {
    const ui = subjectUI({ subject: 'math' });
    ui.state.account.is_parent = parent;
    ui.state.account.child_username = parent ? 'child' : '';
    ui.state.resources.papers = copy(mathCatalog.papers);
    ui.state.resources.knowledge = copy(mathCatalog.knowledge);
    const questions = paper.questions.map((question) => {
        const publicQuestion = {};
        for (const key of ['id', 'type', 'prompt', 'points', 'options', 'diagram_url', 'diagram_alt', 'difficulty', 'hints', 'unit', 'knowledge_items', 'activity']) {
            if (Object.hasOwn(question, key)) publicQuestion[key] = copy(question[key]);
        }
        if (question.fields) publicQuestion.fields = question.fields.map((field) => {
            const result = {};
            for (const key of ['id', 'label', 'format', 'unit', 'hint', 'points']) if (Object.hasOwn(field, key)) result[key] = field[key];
            return result;
        });
        return publicQuestion;
    });
    const initial = { id: 'a'.repeat(32), paper_id: paper.id, paper_title: paper.title,
        status: 'in_progress', questions, answers: {}, workings: {}, index: 0, revision: 0,
        started_at: '2026-11-13T12:00:00+08:00', time_minutes: paper.time_minutes, scope: paper.scope, grading_note: paper.grading_note,
        knowledge_sections: paper.knowledge_sections };
    ui.state.activeAttempt = pending ? { ...copy(initial), answers: { q09: { answer: '724' } }, index: 8, revision: 1 } : null;
    ui.state.resultPayload = {
        id: initial.id, paper_id: paper.id, paper_title: paper.title, score: 100, max_score: 100,
        base_score: 90, base_max_score: 90, challenge_score: 10, challenge_max_score: 10,
        total: 32, correct_count: 32, partial_count: 0, submitted_at: '2026-11-13T13:00:00+08:00',
        grading_note: paper.grading_note, status: 'submitted', knowledge_sections: paper.knowledge_sections,
        questions: paper.questions.map((question) => ({
            ...questions.find((q) => q.id === question.id), correct: true, earned_points: question.points,
            user_answer: question.type === 'choice' ? question.options.find((option) => option.id === question.answer).text : '',
            correct_answer: question.type === 'choice' ? question.options.find((option) => option.id === question.answer).text : '',
            fields: (question.fields || []).map((field) => ({ ...field, user_answer: field.answer, correct_answer: field.answer, correct: true, earned_points: field.points })),
            explanation: question.explanation, working: '', self_check: question.self_check,
        })),
    };
    const endpoint = `/api/subjects/math/attempts/${initial.id}`;
    ui.state.routes['/api/subjects/math/attempts/current'] = () => ({ data: { attempt: copy(ui.state.activeAttempt) } });
    ui.state.routes[`/api/subjects/math/papers/${paper.id}/attempts`] = () => {
        if (ui.state.startReply) return ui.state.startReply();
        ui.state.activeAttempt ||= copy(initial);
        return { data: { attempt: copy(ui.state.activeAttempt) } };
    };
    ui.state.routes[endpoint] = (call) => {
        if (call.method === 'GET') return { data: { attempt: copy(ui.state.activeAttempt) } };
        if (ui.state.saveReply) return ui.state.saveReply(call);
        if (!ui.state.activeAttempt) return { status: 409, data: { error: '这份练习已结束' } };
        Object.assign(ui.state.activeAttempt, copy(call.body));
        return { data: { revision: call.body.revision } };
    };
    ui.state.routes[endpoint + '/abandon'] = () => {
        ui.state.activeAttempt = null;
        return { data: { ok: true } };
    };
    ui.state.routes[endpoint + '/submit'] = (call) => {
        if (ui.state.submitReply) return ui.state.submitReply(call);
        ui.state.activeAttempt = null;
        ui.state.resources.records = [{ id: initial.id, paper_title: paper.title, score: ui.state.resultPayload.score, submitted_at: '2026-11-13', status: 'submitted' }];
        return { data: { result: copy(ui.state.resultPayload) } };
    };
    ui.state.routes[`/api/subjects/math/records/${initial.id}`] = () => ({ data: { result: copy(ui.state.resultPayload) } });
    vm.runInContext(practiceSource, ui.context);
    ui.practice = ui.context.window.subjectPractice;
    ui.inputs = () => ui.field('practice-answer-fields').querySelectorAll('input');
    ui.jump = (number) => ui.field('practice-question-grid').children[number - 1].fire('click');
    ui.start = () => ui.practice.start(paper.id);
    void ui.api.acceptSession({ access_token: 'alice-token', username: 'alice' });
    return ui;
}

test('unit practice is filterable only on the math site and only completed answers show their points', async () => {
    const ui = practiceUI({ paper: unitPaper });
    await ui.flush();
    assert.doesNotMatch(subjectUI().field('paper-phase-filter').textContent, /单元练习/);
    const filter = ui.field('paper-phase-filter');
    assert.match(filter.textContent, /单元练习/);
    filter.value = 'practice';
    await filter.fire('change');
    assert.equal(ui.field('papers-list').children.length, 1);
    assert.match(ui.field('papers-list').textContent, /4–7单元/);
    await ui.start();
    const panel = ui.field('practice-question-knowledge');
    assert.equal(panel.hidden, true);
    await ui.field('practice-choice-options').children[0].fire('click');
    assert.equal(panel.open, true);
    assert.match(panel.textContent, /多位数的读法/);
    assert.doesNotMatch(panel.textContent, /参考答案|解析/);
    panel.open = false;
    await ui.field('practice-choice-options').children[1].fire('click');
    assert.equal(panel.open, false);
    await ui.jump(19);
    assert.equal(panel.hidden, true);
    assert.match(ui.field('practice-activity-task').textContent, /圆规/);
    assert.doesNotMatch(ui.field('practice-activity-task').textContent, /3厘米/);
    const [a, b] = ui.inputs();
    a.value = '3';
    await a.fire('input');
    assert.equal(panel.hidden, true);
    b.value = '3';
    await b.fire('input');
    assert.equal(panel.open, true);
    assert.match(panel.textContent, /圆心、半径和直径/);
    b.value = ' ';
    await b.fire('input');
    assert.equal(panel.hidden, true);
    await ui.practice.flush();
});

test('unit review links every point to its questions and restores activity checks in records', async () => {
    const ui = practiceUI({ paper: unitPaper });
    await ui.flush();
    await ui.start();
    const payload = ui.state.resultPayload;
    Object.assign(payload, { score: 98, correct_count: 31, base_score: 88 });
    Object.assign(payload.questions[19], { correct: false, earned_points: 0 });
    await ui.field('practice-submit').fire('click');
    await ui.field('practice-submit-confirm').fire('click');
    const panel = ui.field('practice-result-knowledge');
    assert.equal(panel.hidden, false);
    assert.match(panel.textContent, /共 28 条/);
    const units = panel.querySelectorAll('details');
    assert.deepEqual(units.map(u => u.open), [false, false, false, true]);
    assert.match(units[3].querySelector('summary').textContent, /23 \/ 25 分/);
    assert.ok(panel.querySelectorAll('li').every(item => item.querySelector('button')));
    const jump = units[3].querySelector('.needs-review');
    assert.match(jump.textContent, /第20题.*需复习/);
    const rows = ui.field('practice-result-questions');
    const question = rows.children[19];
    question.open = false;
    await jump.fire('click');
    assert.equal(question.open, true);
    assert.equal(ui.state.focused, question.querySelector('summary'));
    assert.equal(question.querySelector('img').src, unitPaper.questions[19].diagram_url);
    assert.match(question.textContent, /动手任务自检.*75°/);
    await question.querySelector('button').fire('click');
    assert.equal(ui.state.focused, panel.querySelector('h3'));
    await ui.field('practice-back').fire('click');
    await ui.practice.showResult(payload.id);
    assert.equal(panel.querySelectorAll('li').length, 28);
    assert.equal(rows.querySelectorAll('.practice-activity').length, 6);
    await ui.field('subject-logout').fire('click');
    assert.equal(panel.hidden, true);
    assert.equal(panel.textContent, '');
    assert.equal(ui.field('practice-question-points-list').textContent, '');
    assert.equal(ui.field('practice-activity-task').textContent, '');
});

test('unfinished math practice is offered on the list without forcing the user into the old question', async () => {
    const ui = practiceUI({ pending: true });
    await ui.flush();
    assert.equal(ui.field('papers-panel').hidden, false);
    assert.equal(ui.field('subject-practice-view').hidden, true);
    assert.equal(ui.field('practice-resume-banner').hidden, false);
    await ui.field('practice-resume').fire('click');
    assert.equal(ui.field('subject-practice-view').hidden, false);
    assert.match(ui.field('practice-question-position').textContent, /9 \/ 32/);
    assert.equal(ui.inputs()[0].value, '724');
});

test('math card starts online practice and preserves typed answers across navigation and server save', async () => {
    const ui = practiceUI();
    await ui.flush();
    const card = ui.field('papers-list').children[0];
    await card.querySelectorAll('button').find((button) => button.textContent === '开始练习').fire('click');
    assert.equal(ui.field('practice-question-prompt').textContent, mathPaper.questions[0].prompt);
    await ui.field('practice-choice-options').children[1].fire('click');
    await ui.jump(9);
    ui.inputs()[0].value = '724';
    await ui.inputs()[0].fire('input');
    await ui.practice.flush();
    assert.deepEqual(ui.state.activeAttempt.answers, { q01: 'b', q09: { answer: '724' } });
    await ui.jump(10);
    await ui.jump(9);
    assert.equal(ui.inputs()[0].value, '724');
    await ui.practice.flush();
});

test('challenge questions keep optional hints closed and save both answer fields independently', async () => {
    const ui = practiceUI();await ui.flush();await ui.start();await ui.jump(31);
    assert.match(ui.field('practice-question-position').textContent, /思维拓展/);
    assert.equal(ui.field('practice-hints').hidden, false);
    assert.equal(ui.field('practice-hints').open, false);
    assert.equal(ui.field('practice-hint-items').children.length, 2);
    const inputs = ui.inputs();
    inputs[0].value = '12';await inputs[0].fire('input');
    inputs[1].value = '11';await inputs[1].fire('input');
    await ui.practice.flush();
    assert.deepEqual(ui.state.activeAttempt.answers.q31, { divisor: '12', remainder: '11' });
    assert.match(ui.field('practice-answer-fields').children[0].textContent, /3 分/);
    assert.equal(ui.field('practice-result').hidden, true);
});

test('failed autosave retains browser recovery and a retry persists it', async () => {
    const ui = practiceUI();await ui.flush();await ui.start();await ui.jump(9);
    ui.state.saveReply = () => ({ status: 503, data: { error: '网络暂时中断' } });
    ui.inputs()[0].value = '724';await ui.inputs()[0].fire('input');await ui.practice.flush();
    assert.equal(ui.field('practice-retry-save').hidden, false);
    assert.match(ui.context.sessionStorage.getItem('itorange-practice:math:alice'), /724/);
    ui.state.saveReply = null;
    await ui.field('practice-retry-save').fire('click');await ui.practice.flush();
    assert.equal(ui.state.activeAttempt.answers.q09.answer, '724');
});

test('submit failure retains answers and retry shows separate basic and challenge scores plus a saved record', async () => {
    const ui = practiceUI();await ui.flush();await ui.start();
    await ui.field('practice-choice-options').children[1].fire('click');
    ui.state.submitReply = () => ({ status: 503, data: { error: '交卷网络中断' } });
    await ui.field('practice-submit').fire('click');
    assert.match(ui.field('practice-submit-warning').textContent, /31/);
    await ui.field('practice-submit-confirm').fire('click');
    assert.equal(ui.field('practice-attempt').hidden, false);
    assert.equal(ui.field('practice-submit').disabled, false);
    const first = ui.state.calls.find((call) => call.url.endsWith('/submit')).body;
    ui.state.submitReply = null;
    await ui.field('practice-submit-confirm').fire('click');
    const second = ui.state.calls.filter((call) => call.url.endsWith('/submit'))[1].body;
    assert.deepEqual(first, second);
    assert.equal(ui.field('practice-result').hidden, false);
    assert.match(ui.field('practice-result-summary').textContent, /基础 90 \/ 90.*拓展 10 \/ 10/);
    assert.equal(ui.field('practice-result-knowledge').hidden, true);
    assert.equal(ui.context.sessionStorage.getItem('itorange-practice:math:alice'), null);
    await ui.field('practice-back').fire('click');
    assert.equal(ui.field('record-count').textContent, '1');
});

test('cancelling abandonment from the recovery banner restores the existing answer instead of blanking it', async () => {
    const ui = practiceUI({ pending: true });await ui.flush();
    await ui.field('practice-resume-abandon').fire('click');
    assert.equal(ui.field('practice-abandon-confirmation').hidden, false);
    await ui.field('practice-abandon-cancel').fire('click');
    assert.equal(ui.inputs()[0].value, '724');
    assert.equal(ui.field('practice-abandon-confirmation').hidden, true);
});

test('abandonment clears recovery without grading and late draft responses cannot reopen it', async () => {
    const ui = practiceUI();await ui.flush();await ui.start();
    const pending = deferred();ui.state.saveReply = () => pending.promise;
    await ui.field('practice-choice-options').children[0].fire('click');
    const saving = ui.practice.flush();await settle();
    await ui.field('practice-abandon').fire('click');
    await ui.field('practice-abandon-confirm').fire('click');
    pending.resolve({ data: { revision: 1 } });await saving;await ui.flush();
    assert.equal(ui.field('subject-practice-view').hidden, true);
    assert.equal(ui.field('papers-panel').hidden, false);
    assert.equal(ui.field('practice-resume-banner').hidden, true);
    assert.equal(ui.context.sessionStorage.getItem('itorange-practice:math:alice'), null);
    assert.equal(ui.state.calls.some((call) => call.url.endsWith('/submit')), false);
});

test('logout while starting an online paper ignores late questions and clears private UI', async () => {
    const ui = practiceUI();await ui.flush();const pending = deferred();
    ui.state.startReply = () => pending.promise;
    const starting = ui.start();await settle();
    await ui.field('subject-logout').fire('click');
    pending.resolve({ data: { attempt: { id: 'a'.repeat(32), paper_title: 'Private late paper', questions: [] } } });
    await starting;
    assert.equal(ui.field('learning-view').hidden, true);
    assert.equal(ui.field('subject-practice-view').hidden, true);
    assert.equal(ui.field('practice-question-prompt').textContent, '');
});

test('parents can read submitted answers while start controls stay disabled', async () => {
    const ui = practiceUI({ parent: true });await ui.flush();
    const card = ui.field('papers-list').children[0];
    const start = card.querySelectorAll('button').find((button) => button.textContent.includes('学生账号'));
    assert.equal(start.disabled, true);
    await ui.start();
    assert.equal(ui.state.calls.some((call) => call.url.endsWith('/attempts')), false);
    await ui.practice.showResult('a'.repeat(32));
    assert.equal(ui.field('practice-result').hidden, false);
    assert.match(ui.field('practice-result-score').textContent, /100/);
});

test('the Chinese writing workspace opens independently and resets with the account', async () => {
    const ui = subjectUI();
    const events = [];
    ui.context.window.subjectWriting = {
        open: () => events.push('open'),
        leaveView: () => events.push('leave'),
        reset: () => events.push('reset'),
    };
    await ui.login();
    assert.equal(ui.field('writing-tab').hidden, false);
    await ui.field('writing-tab').fire('click');
    assert.equal(ui.field('writing-panel').hidden, false);
    assert.equal(ui.field('papers-panel').hidden, true);
    assert.ok(events.includes('open'));
    assert.equal(ui.state.calls.some((call) => call.url === '/api/subjects/chinese/writing'), false);
    await ui.field('papers-tab').fire('click');
    assert.equal(ui.field('writing-panel').hidden, true);
    assert.ok(events.includes('leave'));
    await ui.field('subject-logout').fire('click');
    assert.ok(events.includes('reset'));
});

test('math keeps its original tabs and does not open the Chinese writing module', async () => {
    const ui = subjectUI({ subject: 'math' });
    const events = [];
    ui.context.window.subjectWriting = { open: () => events.push('open'), leaveView() {}, reset() {} };
    await ui.login();
    assert.equal(ui.field('writing-tab').hidden, true);
    await ui.field('knowledge-tab').fire('click');
    assert.deepEqual(events, []);
    assert.equal(ui.field('writing-panel').hidden, true);
});

test('Chinese dictation opens through its own module and stops on navigation and logout', async () => {
    const ui = subjectUI();
    const events = [];
    ui.context.window.subjectDictation = {
        open: () => events.push('open'),
        leaveView: () => events.push('leave'),
        reset: () => events.push('reset'),
    };
    await ui.login();
    assert.equal(ui.field('dictation-tab').hidden, false);
    await ui.field('dictation-tab').fire('click');
    assert.equal(ui.field('dictation-panel').hidden, false);
    assert.equal(ui.field('writing-panel').hidden, true);
    assert.ok(events.includes('open'));
    assert.equal(ui.state.calls.some((call) => call.url === '/api/subjects/chinese/dictation'), false);
    await ui.field('papers-tab').fire('click');
    assert.equal(ui.field('dictation-panel').hidden, true);
    assert.ok(events.includes('leave'));
    await ui.field('subject-logout').fire('click');
    assert.ok(events.includes('reset'));
});

test('math does not expose the Chinese dictation workspace', async () => {
    const ui = subjectUI({ subject: 'math' });
    const events = [];
    ui.context.window.subjectDictation = { open: () => events.push('open'), leaveView() {}, reset() {} };
    await ui.login();
    assert.equal(ui.field('dictation-tab').hidden, true);
    await ui.field('knowledge-tab').fire('click');
    assert.equal(ui.field('dictation-panel').hidden, true);
    assert.deepEqual(events, []);
});

const moyuSource = fs.readFileSync(path.join(__dirname, 'static/js/subject-moyu.js'), 'utf8');
function loadMoyu(subject) {
    const root = path.join(__dirname, 'subject_content', subject, 'moyu');
    const catalog = JSON.parse(fs.readFileSync(path.join(root, 'catalog.json'), 'utf8'));
    const courses = catalog.courses.map(({ id }) => JSON.parse(fs.readFileSync(path.join(root, 'courses', id + '.json'), 'utf8')));
    return { catalog, courses };
}
const mathMoyu = loadMoyu('math'), chineseMoyu = loadMoyu('chinese');
const moyuCourses = mathMoyu.courses;
const moyuLesson = moyuCourses.find((item) => item.id === 'moyu-math-course-1');
const moyuCopy = (value) => JSON.parse(JSON.stringify(value));

function moyuUI({ subject = 'math', parent = false, storage, href } = {}) {
    const ui = subjectUI({ subject, storage, href });
    const { catalog, courses } = subject === 'math' ? mathMoyu : chineseMoyu;
    const prefix = `/api/subjects/${subject}/moyu/courses`;
    ui.state.account.is_parent = parent;
    ui.state.account.child_username = parent ? 'child' : '';
    const items = catalog.courses.map((metadata) => {
        const content = courses.find((item) => item.id === metadata.id);
        ui.state.routes[`${prefix}/${metadata.id}`] = () => ui.state.moyuCourseReply?.() || { data: { course: moyuCopy(content) } };
        return { ...metadata, lesson_count: content.lessons.length, source_slide_count: content.source.slide_count };
    });
    ui.state.routes[prefix] = () => ui.state.moyuListReply?.() || { data: { items, count: items.length } };
    vm.runInContext(moyuSource, ui.context);
    ui.moyu = ui.context.window.subjectMoyu;
    ui.openMoyu = async () => { await ui.field('moyu-tab').fire('click'); await ui.flush(); };
    ui.openCourse = async (index = 0) => { await ui.field('moyu-course-list').children[index].querySelector('button').fire('click'); await ui.flush(); };
    ui.lesson = async (index) => { await ui.field('moyu-lesson-list').children[index].fire('click'); };
    return ui;
}

test('Moyu teaching loads separate catalogs on demand, including direct links', async () => {
    const ui = moyuUI(); await ui.login();
    assert.equal(ui.field('moyu-tab').hidden, false);
    await ui.openMoyu();
    assert.equal(ui.field('moyu-panel').hidden, false);
    assert.equal(ui.field('papers-panel').hidden, true);
    assert.equal(ui.field('moyu-course-list').children.length, moyuCourses.length);
    assert.match(ui.field('moyu-course-list').textContent, /课程1/);
    assert.match(ui.field('moyu-course-list').textContent, /8 个小节/);
    assert.ok(ui.state.calls.some((call) => call.url === '/api/subjects/math/moyu/courses'));
    assert.equal(ui.state.calls.some((call) => call.url === '/api/subjects/math/moyu'), false);
    assert.deepEqual(ui.state.calls.filter((call) => call.url.includes('/moyu/')).map((call) => call.method), ['GET']);
    const chinese = moyuUI({ subject: 'chinese' }); await chinese.login();
    assert.equal(chinese.state.calls.some((call) => call.url.includes('/moyu')), false);
    assert.equal(chinese.field('moyu-tab').hidden, false);
    await chinese.openMoyu();
    assert.match(chinese.field('moyu-course-list').textContent, /一分钟的小麻烦/);
    assert.match(chinese.field('moyu-course-list').textContent, /作文写得更紧/);
    assert.equal(chinese.field('moyu-course-list').children.length, chineseMoyu.courses.length);
    assert.equal(chinese.state.calls.at(-1).url, '/api/subjects/chinese/moyu/courses');
    const direct = moyuUI({ subject: 'chinese', href: 'https://chinese.itorange.online/#moyu' });
    await direct.login(); await direct.flush();
    assert.equal(direct.field('moyu-panel').hidden, false);
    assert.equal(direct.field('moyu-course-list').children.length, chineseMoyu.courses.length);
    await direct.field('learning-tabs').fire('keydown', { key: 'ArrowLeft' });
    assert.equal(direct.field('knowledge-panel').hidden, false);
});

test('the course reader exposes chapter navigation and source pages while answers and hints begin closed', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse();
    assert.equal(ui.field('moyu-home').hidden, true);
    assert.equal(ui.field('moyu-reader').hidden, false);
    assert.equal(ui.field('moyu-lesson-list').children.length, 8);
    assert.equal(ui.field('moyu-prev').disabled, true);
    assert.equal(ui.field('moyu-course-title').textContent, moyuLesson.title);
    assert.match(ui.field('moyu-course-source').textContent, /Moyu/);
    assert.match(ui.field('moyu-lesson-source').textContent, /课件第/);
    assert.ok(ui.field('moyu-lesson-content').querySelectorAll('details').every((detail) => detail.open === false));
    await ui.field('moyu-next').fire('click');
    assert.equal(ui.field('moyu-lesson-title').textContent, moyuLesson.lessons[1].title);
    assert.equal(ui.field('moyu-prev').disabled, false);
    assert.equal(ui.field('moyu-lesson-list').children[1].getAttribute('aria-current'), 'step');
    await ui.lesson(7); assert.match(ui.field('moyu-next').textContent, /完成本课/);
    await ui.field('moyu-next').fire('click');
    assert.equal(ui.field('moyu-home').hidden, false);
    assert.equal(ui.field('moyu-reader').hidden, true);
    assert.equal(ui.field('record-count').textContent, '0');
});

test('self checks accept full-width integer answers, reject wrong units, and preserve input through chapter navigation', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse();
    const question = ui.field('moyu-lesson-content').querySelector('.moyu-question');
    const form = question.querySelector('form'), inputs = form.querySelectorAll('input');
    await form.fire('submit'); assert.match(question.querySelector('.moyu-answer-feedback').textContent, /每个答题栏/);
    inputs[0].value = '３'; await inputs[0].fire('input'); inputs[1].value = '２'; await inputs[1].fire('input');
    await form.fire('submit'); assert.match(question.querySelector('.moyu-answer-feedback').textContent, /都答对/);
    inputs[1].value = '2米'; await inputs[1].fire('input'); await form.fire('submit');
    assert.equal(inputs[1].getAttribute('aria-invalid'), 'true');
    assert.match(question.querySelector('.moyu-answer-feedback').textContent, /1 \/ 2/);
    await ui.lesson(1); await ui.lesson(0);
    assert.deepEqual(ui.field('moyu-lesson-content').querySelectorAll('input').map((input) => input.value), ['３', '2米']);
    assert.equal(ui.state.calls.filter((call) => call.url.includes('/moyu/') && call.method !== 'GET').length, 0);
});

test('transfer and age diagrams update both quantities and test the strict boundary', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse();
    await ui.lesson(2);
    let diagram = ui.field('moyu-lesson-content').querySelector('.moyu-diagram');
    let range = diagram.querySelector('input');
    assert.equal(Number(range.value), 0);
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /A 224 人，B 145 人/);
    range.value = '39'; await range.fire('input');
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /A 185 人，B 184 人/);
    range.value = '40'; await range.fire('input');
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /A 184 人，B 185 人/);
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /满足 A 少于 B/);
    await ui.lesson(5);
    diagram = ui.field('moyu-lesson-content').querySelector('.moyu-diagram'); range = diagram.querySelector('input');
    assert.equal(Number(range.value), 0);
    range.value = '4'; await range.fire('input');
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /爸爸 42 岁，小明 14 岁/);
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /年龄差仍是 28 岁/);
    assert.match(diagram.querySelector('.moyu-diagram-status').textContent, /正好是小明的 3 倍/);
});

test('course load failure can retry, and leaving the tab ignores a late course response', async () => {
    const ui = moyuUI(); await ui.login();
    ui.state.moyuListReply = () => ({ status: 503, data: { error: '课程暂不可用' } });
    await ui.openMoyu(); assert.equal(ui.field('moyu-retry').hidden, false);
    assert.match(ui.field('moyu-message').textContent, /暂不可用/);
    ui.state.moyuListReply = null; await ui.field('moyu-retry').fire('click'); await ui.flush();
    assert.equal(ui.field('moyu-course-list').children.length, moyuCourses.length);
    const late = deferred(); ui.state.moyuCourseReply = () => late.promise;
    const request = ui.openCourse(); await settle();
    await ui.field('knowledge-tab').fire('click');
    late.resolve({ data: { course: moyuCopy(moyuLesson) } }); await request; await ui.flush();
    assert.equal(ui.field('moyu-panel').hidden, true);
    assert.equal(ui.field('moyu-reader').hidden, true);
    assert.equal(ui.field('knowledge-panel').hidden, false);
});

test('account switching and logout clear private exercise input and invalidate pending course loads', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse();
    const input = ui.field('moyu-lesson-content').querySelector('input'); input.value = 'private answer'; await input.fire('input');
    await ui.api.acceptSession({ access_token: 'bob-token', username: 'bob' }); await ui.flush();
    assert.equal(ui.field('moyu-lesson-content').textContent, '');
    assert.equal(ui.field('moyu-reader').hidden, true);
    await ui.openMoyu(); await ui.openCourse();
    assert.equal(ui.field('moyu-lesson-content').querySelector('input').value, '');
    const late = deferred(); ui.state.moyuCourseReply = () => late.promise;
    const opening = ui.moyu.openCourse(moyuLesson.id); await settle();
    await ui.field('subject-logout').fire('click');
    late.resolve({ data: { course: moyuCopy(moyuLesson) } }); await opening; await ui.flush();
    assert.equal(ui.field('moyu-reader').hidden, true);
    assert.equal(ui.field('moyu-course-list').children.length, 0);
    assert.equal(ui.field('moyu-lesson-content').textContent, '');
});

test('parents may read and try the course without writing student learning data', async () => {
    const ui = moyuUI({ parent: true }); await ui.login(); await ui.openMoyu(); await ui.openCourse();
    assert.equal(ui.field('moyu-reader').hidden, false);
    assert.equal(ui.field('moyu-course-list').querySelector('button').disabled, false);
    const form = ui.field('moyu-lesson-content').querySelector('form');
    form.querySelectorAll('input').forEach((input, index) => { input.value = index ? '2' : '3'; });
    await form.fire('submit');
    assert.match(ui.field('moyu-lesson-content').querySelector('.moyu-answer-feedback').textContent, /都答对/);
    assert.equal(ui.state.calls.some((call) => call.url.includes('/moyu/') && call.method !== 'GET'), false);
});


test('Chinese Moyu offers feedback for each choice, step-by-step reading and closed annotations', async () => {
    const ui = moyuUI({ subject: 'chinese', parent: true });
    await ui.login('alice_parent'); await ui.openMoyu(); await ui.openCourse();
    const content = ui.field('moyu-lesson-content');
    assert.equal(ui.field('moyu-lesson-list').children.length, 8);
    assert.match(ui.field('moyu-course-number').textContent, /第 1 课/);
    for (const [i, lesson] of chineseMoyu.courses[0].lessons.entries()) {
        await ui.field('moyu-outline-toggle').fire('click');
        assert.equal(ui.field('moyu-outline-toggle').getAttribute('aria-expanded'), 'true');
        await ui.lesson(i);
        assert.equal(ui.field('moyu-outline-toggle').getAttribute('aria-expanded'), 'false');
        assert.equal(ui.field('moyu-lesson-title').textContent, lesson.title);
        assert.ok(content.querySelectorAll('details').every((item) => !item.open));
        for (const question of lesson.questions) {
            const items = content.querySelectorAll('.moyu-choice');
            const feedback = content.querySelector('.moyu-answer-feedback');
            assert.equal(feedback.textContent, '');
            assert.equal(items.length, question.choices.length);
            for (const [index, choice] of question.choices.entries()) {
                await items[index].fire('click');
                assert.equal(feedback.textContent, choice.feedback);
                assert.equal(items[index].getAttribute('aria-pressed'), 'true');
                assert.equal(items.filter(item => item.getAttribute('aria-pressed') === 'true').length, 1);
            }
        }
        if (lesson.id === 'tap') {
            const next = content.querySelector('.moyu-passage').querySelector('button');
            assert.equal(content.querySelectorAll('.moyu-part').length, 1);
            await next.fire('click');
            assert.equal(content.querySelectorAll('.moyu-part').length, 2);
            await next.fire('click');
            assert.equal(content.querySelectorAll('.moyu-part').length, 3);
            assert.equal(next.hidden, true);
        }
        if (lesson.id === 'reading') assert.equal(content.querySelectorAll('.moyu-annotation').length, 5);
    }
    await ui.lesson(0);
    assert.equal(content.querySelectorAll('.moyu-choice')[1].getAttribute('aria-pressed'), 'true');
    await ui.field('subject-logout').fire('click');
    assert.equal(content.textContent, '');
    assert.ok(ui.state.calls.filter(call => call.url.includes('/moyu/')).every(call =>
        call.method === 'GET' && call.url.startsWith('/api/subjects/chinese/')));
});

test('Chinese Moyu course two renders the three writing stages and keeps its single-task editor focused', async () => {
    const ui = moyuUI({ subject: 'chinese' });
    await ui.login(); await ui.openMoyu(); await ui.openCourse(1);
    const content = ui.field('moyu-lesson-content');
    assert.equal(ui.field('moyu-lesson-list').children.length, 3);
    assert.match(ui.field('moyu-course-number').textContent, /第 2 课/);
    assert.match(ui.field('moyu-course-title').textContent, /更紧、更真/);
    await ui.lesson(0);
    assert.match(content.textContent, /把下面的流水账改成 60～80 字/);
    assert.equal(content.querySelectorAll('.moyu-topics').length, 0);
    assert.ok(content.querySelector('textarea'));
    assert.equal(content.querySelector('textarea').getAttribute('aria-label'), '瘦身练习正文');
    await ui.lesson(1);
    assert.match(content.textContent, /把两句话各改写一遍/);
    assert.equal(content.querySelectorAll('.moyu-choice').length, 2);
    assert.ok(content.querySelector('textarea'));
    await ui.lesson(2);
    assert.match(content.textContent, /写下你的发现/);
    assert.equal(content.querySelector('.moyu-topics').querySelectorAll('button').length, 3);
    assert.equal(content.querySelector('textarea'), null);
    await content.querySelector('.moyu-topics').querySelector('button').fire('click');
    assert.ok(content.querySelector('textarea'));
    assert.match(content.querySelector('textarea').getAttribute('aria-label'), /毛线团正文/);
    assert.equal(content.querySelector('.moyu-review').querySelectorAll('input').length, 3);
});

test('Chinese compositions count Han characters and keep independent topic and account drafts', async () => {
    const storage = new Map();
    const open = async (username) => {
        const ui = moyuUI({ subject: 'chinese', storage });
        await ui.login(username); await ui.openMoyu(); await ui.openCourse(); await ui.lesson(7);
        return ui;
    };
    const ui = await open('alice');
    const content = ui.field('moyu-lesson-content');
    const topics = content.querySelector('.moyu-topics').querySelectorAll('button');
    assert.equal(topics.length, 4);
    assert.equal(content.querySelector('textarea'), null);
    await topics[0].fire('click');
    const text = content.querySelector('textarea');
    for (const [length, message] of [[149, '还差 1 字'], [150, '字数合适'], [200, '字数合适'], [201, '超出 1 字']]) {
        text.value = '字'.repeat(length) + '！ 123ab\n';
        await text.fire('input');
        assert.ok(content.querySelector('.moyu-count').textContent.includes(length + ' 字 · ' + message));
    }
    text.value = '我很着急，瓶盖怎么也拧不动。';
    await text.fire('input');
    assert.match(content.querySelector('.moyu-reminder').textContent, /把“很着急”/);
    const tick = content.querySelector('.moyu-review').querySelector('input');
    tick.checked = true; await tick.fire('change');
    await topics[1].fire('click');
    assert.equal(content.querySelector('textarea').value, '');
    assert.equal(content.querySelector('input').checked, false);
    const secondText = content.querySelector('textarea');
    secondText.value = '鞋带越拉越紧。'; await secondText.fire('input');
    await topics[0].fire('click');
    assert.equal(content.querySelector('textarea').value, text.value);
    assert.equal(content.querySelector('input').checked, true);
    assert.ok(ui.state.calls.filter(call => call.url.includes('/moyu/')).every(call => call.method === 'GET'));
    await ui.field('subject-logout').fire('click');
    const other = await open('bob');
    const otherContent = other.field('moyu-lesson-content');
    await otherContent.querySelector('.moyu-topics').querySelector('button').fire('click');
    assert.equal(otherContent.querySelector('textarea').value, '');
    await other.field('subject-logout').fire('click');
    const restored = await open('alice');
    const restoredContent = restored.field('moyu-lesson-content');
    assert.equal(restoredContent.querySelector('textarea').value, text.value);
    await restoredContent.querySelector('.moyu-topics').querySelectorAll('button')[1].fire('click');
    assert.equal(restoredContent.querySelector('textarea').value, secondText.value);
});

test('Chinese Moyu keeps the in-session draft and warns if the browser blocks local storage', async () => {
    const ui = moyuUI({ subject: 'chinese' });
    await ui.login(); await ui.openMoyu(); await ui.openCourse();
    ui.context.localStorage.setItem = ui.context.localStorage.getItem = () => { throw new Error('Quota exceeded'); };
    await ui.lesson(7);
    const content = ui.field('moyu-lesson-content');
    await content.querySelector('.moyu-topics').querySelectorAll('button')[3].fire('click');
    const text = content.querySelector('textarea');
    text.value = '挤最后一点牙膏。'; await text.fire('input');
    assert.match(content.textContent, /保存失败/);
    await ui.lesson(6); await ui.lesson(7);
    assert.equal(content.querySelector('textarea').value, text.value);
    assert.match(content.textContent, /保存失败/);
});

test('both published math Moyu courses render every chapter and keep reference solutions closed until requested', async () => {
    assert.equal(moyuCourses.length, 2);
    const ui = moyuUI(); await ui.login(); await ui.openMoyu();
    assert.match(ui.field('moyu-course-list').textContent, /课程2/);
    assert.match(ui.field('moyu-course-list').textContent, /19 页课件/);
    for (let courseIndex = 0; courseIndex < moyuCourses.length; courseIndex += 1) {
        const content = moyuCourses[courseIndex];
        await ui.openCourse(courseIndex);
        assert.equal(ui.field('moyu-course-title').textContent, content.title);
        assert.match(ui.field('moyu-course-number').textContent, new RegExp(`课程${content.number}`));
        for (let chapter = 0; chapter < content.lessons.length; chapter += 1) {
            await ui.lesson(chapter);
            const lesson = content.lessons[chapter];
            assert.equal(ui.field('moyu-lesson-title').textContent, lesson.title);
            assert.match(ui.field('moyu-lesson-source').textContent, new RegExp(lesson.source_slides[0]));
            assert.ok(ui.field('moyu-lesson-content').textContent.includes(lesson.intro));
            assert.equal(ui.field('moyu-lesson-content').querySelectorAll('.moyu-question').length, lesson.questions.length);
            assert.ok(ui.field('moyu-lesson-content').querySelectorAll('details').every((detail) => detail.open === false));
        }
        await ui.field('moyu-next').fire('click');
        assert.equal(ui.field('moyu-home').hidden, false);
        assert.equal(ui.field('moyu-course-list').children.length, 2);
    }
    assert.equal(ui.state.calls.some((call) => call.url.includes('/moyu/') && call.method !== 'GET'), false);
});

test('course two self checks validate all cases, including zero remainders and both football records', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse(1);
    const content = moyuCourses[1];
    assert.equal(content.id, 'moyu-math-course-2');
    let checked = 0;
    for (let chapter = 0; chapter < content.lessons.length; chapter += 1) {
        await ui.lesson(chapter);
        const questions = ui.field('moyu-lesson-content').querySelectorAll('.moyu-question');
        for (let index = 0; index < questions.length; index += 1) {
            const question = content.lessons[chapter].questions[index];
            const rendered = questions[index], form = rendered.querySelector('form');
            const inputs = form.querySelectorAll('input');
            assert.equal(inputs.length, question.fields.length);
            inputs.forEach((input, field) => { input.value = question.fields[field].answer; });
            await form.fire('submit');
            assert.match(rendered.querySelector('.moyu-answer-feedback').textContent, /都答对/);
            assert.ok(rendered.querySelectorAll('details').every((detail) => detail.open === false));
            if (question.id === 'dividend-remainders') {
                inputs[0].value = '0'; await form.fire('submit');
                assert.equal(inputs[0].getAttribute('aria-invalid'), 'true');
                assert.match(rendered.querySelector('.moyu-answer-feedback').textContent, /4 \/ 5/);
            }
            if (question.id === 'football-wins') {
                const firstLoss = question.fields.findIndex((field) => field.id === 'loss1');
                assert.notEqual(firstLoss, -1);
                inputs[firstLoss].value = '1'; await form.fire('submit');
                assert.equal(inputs[firstLoss].getAttribute('aria-invalid'), 'true');
                assert.match(rendered.querySelector('.moyu-answer-feedback').textContent, /5 \/ 6/);
            }
            checked += 1;
        }
    }
    assert.equal(checked, 7);
    assert.equal(ui.state.calls.filter((call) => call.url.includes('/moyu/') && call.method !== 'GET').length, 0);
});

test('switching between courses retains each course draft without copying it into the other course', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse(0);
    const firstInput = ui.field('moyu-lesson-content').querySelector('.moyu-question').querySelector('input');
    firstInput.value = 'course one draft'; await firstInput.fire('input');
    await ui.field('moyu-back').fire('click'); await ui.openCourse(1);
    const secondInput = ui.field('moyu-lesson-content').querySelector('.moyu-question').querySelector('input');
    assert.equal(secondInput.value, '');
    secondInput.value = 'course two draft'; await secondInput.fire('input');
    await ui.field('moyu-back').fire('click'); await ui.openCourse(0);
    assert.equal(ui.field('moyu-lesson-content').querySelector('.moyu-question').querySelector('input').value, 'course one draft');
    await ui.field('moyu-back').fire('click'); await ui.openCourse(1);
    assert.equal(ui.field('moyu-lesson-content').querySelector('.moyu-question').querySelector('input').value, 'course two draft');
    assert.match(ui.field('moyu-course-number').textContent, /课程2/);
    assert.equal(ui.field('moyu-prev').disabled, true);
});

test('football and vase classification tables start folded and retain every checked case when opened', async () => {
    const ui = moyuUI(); await ui.login(); await ui.openMoyu(); await ui.openCourse(1);
    const content = moyuCourses[1];
    let foldedTables = 0;
    for (let chapter = 0; chapter < content.lessons.length; chapter += 1) {
        const expected = content.lessons[chapter].blocks.filter((block) => block.type === 'table' && block.reveal);
        if (!expected.length) continue;
        await ui.lesson(chapter);
        const tables = ui.field('moyu-lesson-content').querySelectorAll('details').filter((detail) => detail.querySelector('table'));
        assert.equal(tables.length, expected.length);
        tables.forEach((detail, index) => {
            assert.equal(detail.open, false);
            assert.equal(detail.querySelector('summary').textContent, expected[index].title);
            detail.open = true;
            assert.deepEqual(detail.querySelectorAll('th').map((cell) => cell.textContent), expected[index].headers);
            assert.deepEqual(detail.querySelectorAll('td').map((cell) => cell.textContent), expected[index].rows.flat());
            foldedTables += 1;
        });
    }
    assert.equal(foldedTables, 2);
});
