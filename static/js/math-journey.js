(() => {
    'use strict';

    const dialog = document.getElementById('math-journey');
    if (!dialog || !window.mathJourneyLevels || !window.mathJourneyBoards) return;
    const { routes, stops, build } = window.mathJourneyLevels;
    const artSource = document.getElementById('journey-art').src;
    let active = null;
    const memory = new Map();

    /* Lucide icons, https://lucide.dev
       ISC License

       Copyright (c) 2026 Lucide Icons and Contributors

       Permission to use, copy, modify, and/or distribute this software for any
       purpose with or without fee is hereby granted, provided that the above
       copyright notice and this permission notice appear in all copies.

       THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
       WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
       MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
       ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
       WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
       ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
       OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

       ---

       The following Lucide icons are derived from the Feather project:

       airplay, alert-circle, alert-octagon, alert-triangle, aperture, arrow-down-circle, arrow-down-left, arrow-down-right, arrow-down, arrow-left-circle, arrow-left, arrow-right-circle, arrow-right, arrow-up-circle, arrow-up-left, arrow-up-right, arrow-up, at-sign, calendar, cast, check, chevron-down, chevron-left, chevron-right, chevron-up, chevrons-down, chevrons-left, chevrons-right, chevrons-up, circle, clipboard, clock, code, columns, command, compass, corner-down-left, corner-down-right, corner-left-down, corner-left-up, corner-right-down, corner-right-up, corner-up-left, corner-up-right, crosshair, database, divide-circle, divide-square, dollar-sign, download, external-link, feather, frown, hash, headphones, help-circle, info, italic, key, layout, life-buoy, link-2, link, loader, lock, log-in, log-out, maximize, meh, minimize, minimize-2, minus-circle, minus-square, minus, monitor, moon, more-horizontal, more-vertical, move, music, navigation-2, navigation, octagon, pause-circle, percent, plus-circle, plus-square, plus, power, radio, rss, search, server, share, shopping-bag, sidebar, smartphone, smile, square, table-2, tablet, target, terminal, trash-2, trash, triangle, tv, type, upload, x-circle, x-octagon, x-square, x, zoom-in, zoom-out

       The MIT License (MIT) (for the icons listed above)

       Copyright (c) 2013-present Cole Bemis

       Permission is hereby granted, free of charge, to any person obtaining a copy
       of this software and associated documentation files (the "Software"), to deal
       in the Software without restriction, including without limitation the rights
       to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
       copies of the Software, and to permit persons to whom the Software is
       furnished to do so, subject to the following conditions:

       The above copyright notice and this permission notice shall be included in all
       copies or substantial portions of the Software.

       THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
       IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
       FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
       AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
       LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
       OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
       SOFTWARE.
    */
    const symbols = {
        ArrowLeft: [["path",{"d":"m12 19-7-7 7-7"}],["path",{"d":"M19 12H5"}]],
        ArrowRight: [["path",{"d":"M5 12h14"}],["path",{"d":"m12 5 7 7-7 7"}]],
        Gamepad2: [["line",{"x1":"6","x2":"10","y1":"11","y2":"11"}],["line",{"x1":"8","x2":"8","y1":"9","y2":"13"}],["line",{"x1":"15","x2":"15.01","y1":"12","y2":"12"}],["line",{"x1":"18","x2":"18.01","y1":"10","y2":"10"}],["path",{"d":"M17.32 5H6.68a4 4 0 0 0-3.978 3.59c-.006.052-.01.101-.017.152C2.604 9.416 2 14.456 2 16a3 3 0 0 0 3 3c1 0 1.5-.5 2-1l1.414-1.414A2 2 0 0 1 9.828 16h4.344a2 2 0 0 1 1.414.586L17 18c.5.5 1 1 2 1a3 3 0 0 0 3-3c0-1.545-.604-6.584-.685-7.258-.007-.05-.011-.1-.017-.151A4 4 0 0 0 17.32 5z"}]],
        Check: [["path",{"d":"M20 6 9 17l-5-5"}]],
        Lightbulb: [["path",{"d":"M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"}],["path",{"d":"M9 18h6"}],["path",{"d":"M10 22h4"}]],
        Map: [["path",{"d":"M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"}],["path",{"d":"M15 5.764v15"}],["path",{"d":"M9 3.236v15"}]],
        RotateCcw: [["path",{"d":"M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}],["path",{"d":"M3 3v5h5"}]],
        Plus: [["path",{"d":"M5 12h14"}],["path",{"d":"M12 5v14"}]],
        Minus: [["path",{"d":"M5 12h14"}]],
        Undo2: [["path",{"d":"M9 14 4 9l5-5"}],["path",{"d":"M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5a5.5 5.5 0 0 1-5.5 5.5H11"}]],
        Ship: [["path",{"d":"M12 10.189V14"}],["path",{"d":"M12 2v3"}],["path",{"d":"M19 13V7a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6"}],["path",{"d":"M19.38 20A11.6 11.6 0 0 0 21 14l-8.188-3.639a2 2 0 0 0-1.624 0L3 14a11.6 11.6 0 0 0 2.81 7.76"}],["path",{"d":"M2 21c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}]],
        X: [["path",{"d":"M18 6 6 18"}],["path",{"d":"m6 6 12 12"}]],
        Star: [["path",{"d":"M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"}]],
        Trophy: [["path",{"d":"M10 14.66v1.626a2 2 0 0 1-.976 1.696A5 5 0 0 0 7 21.978"}],["path",{"d":"M14 14.66v1.626a2 2 0 0 0 .976 1.696A5 5 0 0 1 17 21.978"}],["path",{"d":"M18 9h1.5a1 1 0 0 0 0-5H18"}],["path",{"d":"M4 22h16"}],["path",{"d":"M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z"}],["path",{"d":"M6 9H4.5a1 1 0 0 1 0-5H6"}]],
    };

    function icon(name) {
        const make = (tag, attrs) => {
            const result = document.createElementNS('http://www.w3.org/2000/svg', tag);
            for (const [k, value] of Object.entries(attrs)) result.setAttribute(k, value);
            return result;
        };
        const svg = make('svg', { viewBox: '0 0 24 24', width: 20, height: 20, fill: 'none',
            stroke: 'currentColor', 'stroke-width': 2.2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
            'aria-hidden': true, class: 'mj-icon' });
        for (const [tag, attrs] of symbols[name]) svg.appendChild(make(tag, attrs));
        return svg;
    }

    function node(tag, className = '', text = '') {
        const element = document.createElement(tag);
        if (className) element.className = className;
        if (text) element.textContent = text;
        return element;
    }

    function button(text, cls, action, symbol) {
        const control = node('button', cls, text);
        control.type = 'button';
        if (symbol) control.prepend(icon(symbol));
        control.addEventListener('click', action);
        return control;
    }

    function island(key) {
        const clip = node('span', 'mj-art');
        const img = node('img');
        img.src = artSource;
        img.alt = '';
        img.draggable = false;
        img.style.left = `${-100 * stops[key].art}%`;
        clip.appendChild(img);
        return clip;
    }

    function session() {
        const state = window.subjectPortal?.getSession();
        return state?.subject === 'math' && state.token && state.account?.username ? state.account.username : '';
    }

    function storageKey(key) {
        return `earthturtle:math:grade4:term1:journey-v1:${encodeURIComponent(active.user)}:${key}`;
    }

    // A single station is a checkpoint. Shared stations have the same key in both routes.
    function progress(key) {
        const name = storageKey(key);
        let saved = memory.get(name) || { wins: 0, part: 0 };
        try {
            const data = JSON.parse(localStorage.getItem(name));
            if (data && Number.isSafeInteger(data.wins) && data.wins >= 0 && data.wins < 1000000 &&
                Number.isInteger(data.part) && data.part >= 0 && data.part < build(key, data.wins).length &&
                (data.wins > saved.wins || (data.wins === saved.wins && data.part > saved.part))) {
                saved = { wins: data.wins, part: data.part };
            }
        } catch (_) { /* Keep playing when browser storage is unavailable. */ }
        return saved;
    }

    function advance(key, wins, part, total) {
        if (!active || session() !== active.user) return;
        const last = progress(key);
        if (last.wins !== wins || last.part !== part) return;
        const next = part + 1 === total ? { wins: wins + 1, part: 0 } : { wins, part: part + 1 };
        const name = storageKey(key);
        memory.set(name, next);
        try { localStorage.setItem(name, JSON.stringify(next)); }
        catch (_) { active.temporary = true; }
    }

    function close(restore = true) {
        const saved = active;
        active = null;
        if (!saved) return;
        if (dialog.open) dialog.close();
        dialog.replaceChildren();
        document.body.classList.remove('mj-open');
        if (restore && session() === saved.user && saved.opener.isConnected) {
            saved.opener.focus({ preventScroll: true });
            window.scrollTo({ top: saved.y, left: saved.x, behavior: 'instant' });
        }
    }

    function open(id, opener) {
        const user = session();
        const route = routes.get(id);
        if (!route || !user || !opener.isConnected) return;
        close(false);
        active = { user, route, opener, x: window.scrollX, y: window.scrollY };
        document.body.classList.add('mj-open');
        map();
        dialog.showModal();
        dialog.querySelector('#journey-title').focus({ preventScroll: true });
    }

    function page(key) {
        const { route } = active;
        const done = route.stops.filter(id => progress(id).wins > 0).length;
        const shell = node('div', 'mj-shell');
        const header = node('header', 'mj-header');
        const back = key ? button('航海图', 'mj-header-action', map, 'Map')
            : button('返回知识点', 'mj-header-action', () => close(), 'ArrowLeft');
        const scope = node('span', 'mj-scope', `四年级上册 · ${route.name} · 知识点学习`);
        const tally = node('span', 'mj-tally', `${done} / ${route.stops.length}`);
        tally.setAttribute('aria-label', `已点亮 ${done} 站，共 ${route.stops.length} 站`);
        tally.prepend(icon('Star'));
        header.append(back, scope, tally);
        if (key) {
            const exit = button('', 'mj-close', () => close(), 'X');
            exit.title = '退出并返回知识点';
            exit.setAttribute('aria-label', exit.title);
            header.appendChild(exit);
        }
        const main = node('div', key ? 'mj-play' : 'mj-overview');
        shell.append(header, main);
        dialog.replaceChildren(shell);
        dialog.scrollTop = 0;
        dialog.dataset.view = key ? 'play' : 'map';
        return main;
    }

    function heading(parent, text) {
        const title = node('h2', '', text);
        title.id = 'journey-title';
        title.tabIndex = -1;
        parent.appendChild(title);
        if (dialog.open) title.focus({ preventScroll: true });
    }

    function nextStop(after = '') {
        const ids = active.route.stops;
        const from = ids.indexOf(after) + 1;
        const order = [...ids.slice(from), ...ids.slice(0, from)];
        return order.find(key => !progress(key).wins && progress(key).part)
            || order.find(key => !progress(key).wins);
    }

    function map() {
        const { route } = active;
        const next = nextStop();
        const main = page();
        const intro = node('div', 'mj-intro');
        heading(intro, next ? '灯塔奇航' : '整条航线都亮了！');
        intro.appendChild(node('p', '', next ? `夜航前，帮船队点亮${route.name === '期中' ? '港口信号塔' : '远海灯塔'}。` : '再航行一次，试试新问题。'));
        const ocean = node('div', 'mj-ocean');
        ocean.style.setProperty('--length', route.stops.length / 2);
        const columns = route.stops.length / 2;
        route.stops.forEach((key, i) => {
            const { wins, part } = progress(key);
            const { name, topic, unit } = stops[key];
            const stop = button('', 'mj-stop', () => play(key));
            stop.dataset.stop = key;
            stop.dataset.state = wins ? 'won' : part ? 'started' : 'new';
            if (next === key) stop.setAttribute('aria-current', 'step');
            const row = i < columns ? 0 : 1;
            const col = row ? route.stops.length - 1 - i : i;
            const mobileRow = Math.floor(i / 2);
            stop.style.setProperty('--col', col + 1);
            stop.style.setProperty('--row', row + 1);
            stop.style.setProperty('--phone-col', (mobileRow % 2 ? 1 - i % 2 : i % 2) + 1);
            stop.style.setProperty('--phone-row', mobileRow + 1);
            if (i < route.stops.length - 1) {
                const path = node('span', 'mj-path');
                path.setAttribute('aria-hidden', 'true');
                path.dataset.link = i === columns - 1 ? 'down' : row ? 'left' : 'right';
                path.dataset.phone = i % 2 ? 'down' : mobileRow % 2 ? 'left' : 'right';
                if (mobileRow % 2) path.classList.add('mj-return');
                stop.appendChild(path);
            }
            const badge = node('span', 'mj-badge', wins ? '' : String(i + 1));
            if (wins) badge.appendChild(icon('Check'));
            const place = node('span', 'mj-place');
            place.append(island(key), badge);
            const label = node('b', '', name);
            const detail = node('small', '', topic);
            const grade = typeof unit === 'number' ? `第 ${unit} 单元` : unit;
            stop.title = `${grade} · ${topic}`;
            const state = wins ? '已点亮，可重玩' : part ? '继续' : '开始';
            stop.setAttribute('aria-label', `${state}第 ${i + 1} 站 ${name}，${stop.title}`);
            stop.append(place, label, detail);
            ocean.appendChild(stop);
        });
        const footer = node('footer', 'mj-launch');
        const target = next || route.stops[0];
        const label = !next ? '再玩一轮' : progress(target).part ? '继续' : '出发';
        const go = button(`${label} · ${stops[target].name}`, 'mj-primary', () => play(target));
        go.appendChild(icon('ArrowRight'));
        footer.append(go, node('small', '', active.temporary ? '进度仅在本次打开页面时保留' : '进度保存在这台设备的当前浏览器'));
        main.append(intro, ocean, footer);
    }

    function play(key) {
        if (!active || session() !== active.user) return;
        const { wins, part } = progress(key);
        const { name, topic, unit } = stops[key];
        const steps = build(key, wins);
        const step = steps[part];
        const main = page(key);
        const info = node('div', 'mj-stage');
        const copy = node('div');
        const grade = typeof unit === 'number' ? `第 ${unit} 单元` : unit;
        copy.appendChild(node('p', 'mj-unit', `${grade} · ${topic}`));
        heading(copy, name);
        const phase = unit !== 9 && unit !== '综合'
            ? ['动手试', '想一想', '举一反三'][part] : '综合任务';
        const meter = node('div', 'mj-phase', `${phase} · ${part + 1} / ${steps.length}`);
        const bar = node('div', 'mj-track');
        for (let i = 0; i < steps.length; i++) bar.appendChild(node('i', i <= part ? 'on' : ''));
        meter.appendChild(bar);
        info.append(island(key), copy, meter);
        main.appendChild(info);

        const form = node('form', 'mj-task');
        const prompt = node('div', 'mj-question');
        const title = node('h3', '', step.title);
        title.id = 'mj-prompt';
        prompt.append(title, node('p', '', step.task));
        const board = node('fieldset');
        board.setAttribute('aria-labelledby', title.id);
        const actions = node('div', 'mj-actions');
        const message = node('div', 'mj-feedback');
        message.setAttribute('role', 'status');
        message.setAttribute('aria-live', 'polite');
        message.hidden = true;
        const note = node('p', 'mj-hint', step.hint);
        const example = node('details', 'mj-example');
        example.hidden = true;
        example.append(node('summary', '', '看看怎样想'), node('p', '', step.why));
        let attempts = 0;
        note.id = 'mj-clue';
        note.hidden = true;
        const hint = button('线索', 'mj-tool', () => {
            note.hidden = !note.hidden;
            hint.setAttribute('aria-expanded', String(!note.hidden));
            actions.scrollIntoView({ block: 'nearest' });
        }, 'Lightbulb');
        hint.setAttribute('aria-expanded', 'false');
        hint.setAttribute('aria-controls', note.id);
        const restart = button('', 'mj-tool', () => play(key), 'RotateCcw');
        restart.title = '重置这一步';
        restart.setAttribute('aria-label', restart.title);
        const check = node('button', 'mj-primary', '验证');
        check.type = 'submit';
        check.prepend(icon('Check'));
        actions.append(restart, hint, check);
        form.appendChild(prompt);
        const previous = steps[part - 1];
        if (step.kind === 'choose' && previous && !['solve', 'choose'].includes(previous.kind)) {
            const lab = node('details', 'mj-revisit');
            lab.appendChild(node('summary', '', '再试试刚才的图'));
            lab.addEventListener('toggle', () => {
                if (!lab.open || lab.querySelector('fieldset')) return;
                const model = node('fieldset');
                model.setAttribute('aria-label', previous.title);
                lab.appendChild(model);
                window.mathJourneyBoards(previous, model, { node, button, icon, changed() {}, review: true });
            });
            form.appendChild(lab);
        }
        form.append(board, note, message, example, actions);
        main.appendChild(form);

        const validate = window.mathJourneyBoards(step, board, {
            node, button, icon, changed() { if (!board.disabled) message.hidden = true; },
        });
        form.addEventListener('submit', event => {
            event.preventDefault();
            if (!active || !form.isConnected || board.disabled || active.user !== session()) return;
            const error = validate();
            message.hidden = false;
            message.className = 'mj-feedback ' + (error ? 'mj-again' : 'mj-good');
            if (error) {
                message.textContent = error;
                attempts += 1;
                example.hidden = attempts < 2;
                actions.scrollIntoView({ block: 'nearest' });
                return;
            }
            board.disabled = true;
            note.hidden = true;
            example.hidden = true;
            const last = part + 1 === steps.length;
            advance(key, wins, part, steps.length);
            const next = nextStop(key);
            const label = !last ? '下一步' : next ? `前往${stops[next].name}` : '查看航海图';
            const proceed = button(label, 'mj-primary', () => {
                if (!last) play(key);
                else if (next) play(next);
                else map();
            });
            proceed.appendChild(icon('ArrowRight'));
            const result = last ? (next ? `${name}已点亮` : '全线点亮，航道畅通！') : '发现规律';
            const success = node('strong', '', result);
            success.prepend(icon(last ? 'Trophy' : 'Check'));
            message.replaceChildren(success, node('p', '', step.why));
            if (last) {
                const visited = active.route.stops.filter(id => progress(id).wins > 0).length;
                dialog.querySelector('.mj-tally').replaceChildren(icon('Star'), document.createTextNode(`${visited} / ${active.route.stops.length}`));
                dialog.querySelector('.mj-tally').setAttribute('aria-label', `已点亮 ${visited} 站，共 ${active.route.stops.length} 站`);
                actions.replaceChildren(button('换题再玩', 'mj-tool', () => play(key), 'RotateCcw'), proceed);
            } else actions.replaceChildren(proceed);
            proceed.focus({ preventScroll: true });
            actions.scrollIntoView({ block: 'nearest' });
        });
    }

    dialog.addEventListener('cancel', event => {
        event.preventDefault();
        close();
    });
    window.mathJourney = {
        supports: id => routes.has(id),
        entry: action => button('知识点学习', 'resource-read mj-entry', action, 'Gamepad2'),
        open, close,
        reset() { close(false); memory.clear(); },
    };
})();
