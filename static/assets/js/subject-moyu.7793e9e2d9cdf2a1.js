(() => {
    'use strict';

    const portal = window.subjectPortal;
    const subject = portal?.getSession().subject;
    if (!['chinese', 'math'].includes(subject)) return;
    const chinese = subject === 'chinese';
    const el = (id) => document.getElementById(id);
    const endpoint = `/subjects/${subject}/moyu/courses`;
    const identifier = /^[a-z0-9][a-z0-9_-]{0,95}$/u;
    let generation = 0;
    let visible = false;
    let courses = null;
    let course = null;
    let lessonIndex = 0;
    let retryCourse = '';
    let answers = new Map();
    const context = () => ({ generation, token: portal.getSession().token });
    const current = (ctx) => visible && ctx.generation === generation && !!ctx.token && ctx.token === portal.getSession().token;

    function node(tag, text = '', className = '') {
        const item = document.createElement(tag);
        if (text !== '') item.textContent = String(text);
        if (className) item.className = className;
        return item;
    }

    function button(text, callback, light = false) {
        const item = node('button', text, `moyu-button${light ? ' moyu-button-light' : ''}`);
        item.type = 'button';
        item.addEventListener('click', callback);
        return item;
    }

    function message(text = '', failed = false) {
        el('moyu-message').textContent = text;
        el('moyu-message').hidden = !text;
        el('moyu-message').className = `feedback${failed ? ' feedback-error' : ''}`;
        el('moyu-retry').hidden = !failed;
    }

    function details(title) {
        const box = node('details', '', 'moyu-details');
        box.open = false;
        box.appendChild(node('summary', title));
        return box;
    }

    function list(items, tag = 'ul') {
        const container = node(tag, '', 'moyu-text-list');
        for (const text of items || []) container.appendChild(node('li', text));
        return container;
    }

    function home(focus = false) {
        course = null;
        lessonIndex = 0;
        retryCourse = '';
        el('moyu-home').hidden = false;
        el('moyu-reader').hidden = true;
        el('moyu-lesson-content').replaceChildren();
        el('moyu-lesson-list').replaceChildren();
        if (focus) el('moyu-course-list').querySelector('button')?.focus();
    }

    function renderCourses() {
        const container = el('moyu-course-list');
        container.replaceChildren();
        el('moyu-course-count').textContent = `共 ${courses.length} 课`;
        el('moyu-empty').hidden = !!courses.length;
        for (const item of courses) {
            const card = node('article', '', 'moyu-course-card');
            const cover = el(`${item.id}-cover`);
            if (cover?.content) card.appendChild(cover.content.cloneNode(true));
            const copy = node('div');
            copy.appendChild(node('span', chinese ? `第 ${item.number} 课` : `课程${item.number}`, 'eyebrow'));
            copy.appendChild(node('h3', item.title));
            copy.appendChild(node('p', item.description, 'moyu-course-description'));
            copy.appendChild(node('p', `${item.lesson_count} 个小节 · ${item.source_slide_count} 页课件${item.duration_minutes ? ` · 建议 ${item.duration_minutes} 分钟` : ''}`, 'moyu-note'));
            if (Array.isArray(item.tags) && item.tags.length) copy.appendChild(node('p', item.tags.join(' / '), 'moyu-course-topics'));
            card.appendChild(copy);
            card.appendChild(button('开始学习', () => openCourse(item.id)));
            container.appendChild(card);
        }
    }

    async function open() {
        if (!portal.getSession().token || portal.getSession().subject !== subject) return;
        if (visible) return;
        visible = true;
        generation += 1;
        home();
        message();
        if (courses) { renderCourses(); return; }
        const ctx = context();
        message('正在加载课程…');
        try {
            const data = await portal.apiRequest(endpoint);
            if (!current(ctx)) return;
            if (!Array.isArray(data.items)) throw new Error('课程目录暂时无法读取。');
            courses = data.items.filter((item) => item && identifier.test(item.id || ''));
            renderCourses();
            message();
        } catch (error) {
            if (current(ctx)) message(error.message || '课程加载失败，请稍后重试。', true);
        }
    }

    async function openCourse(id) {
        if (!visible || !portal.getSession().token || !identifier.test(id || '')) return;
        generation += 1;
        retryCourse = id;
        const ctx = context();
        message('正在打开课程…');
        try {
            const data = await portal.apiRequest(`${endpoint}/${encodeURIComponent(id)}`);
            if (!current(ctx)) return;
            const value = data.course;
            if (!value || value.id !== id || !Array.isArray(value.lessons) || !value.lessons.length) throw new Error('课程内容暂时无法读取。');
            course = value;
            lessonIndex = 0;
            retryCourse = '';
            el('moyu-home').hidden = true;
            el('moyu-reader').hidden = false;
            el('moyu-course-number').textContent = chinese ? `Moyu 小课堂 · 第 ${value.number} 课` : `moyu教学 · 课程${value.number}`;
            el('moyu-course-title').textContent = value.title;
            const source = value.source || {};
            el('moyu-course-source').textContent = [source.title, source.author, source.date].filter(Boolean).join(' · ');
            renderLesson();
            message();
            el('moyu-course-title').focus({ preventScroll: true });
            if (chinese) el('moyu-reader').scrollIntoView?.({ block: 'start' });
        } catch (error) {
            if (current(ctx)) message(error.message || '课程打开失败，请稍后重试。', true);
        }
    }

    function bar(container, label, amount, maximum, secondary = false) {
        const row = node('div', '', 'moyu-bar-row');
        row.appendChild(node('span', label, 'moyu-bar-label'));
        const track = node('div', '', 'moyu-bar-track');
        const fill = node('div', '', `moyu-bar-fill${secondary ? ' moyu-bar-fill-secondary' : ''}`);
        fill.style.width = `${Math.max(0, Math.min(100, 100 * amount / maximum))}%`;
        fill.setAttribute('aria-hidden', 'true');
        track.appendChild(fill);
        row.appendChild(track);
        row.appendChild(node('strong', String(amount), 'moyu-bar-value'));
        container.appendChild(row);
    }

    function slider(parent, label, max, initial, update) {
        const controls = node('div', '', 'moyu-diagram-controls');
        const labelNode = node('label', label);
        const range = node('input');
        range.type = 'range'; range.min = '0'; range.max = String(max); range.step = '1'; range.value = String(initial);
        range.setAttribute('aria-label', label);
        labelNode.appendChild(range);
        const output = node('output');
        output.setAttribute('aria-live', 'polite');
        const change = (amount) => {
            range.value = String(Math.min(max, Math.max(0, amount)));
            output.textContent = String(range.value);
            update(Number(range.value));
        };
        range.addEventListener('input', () => change(Number(range.value)));
        const decrease = button('−1', () => change(Number(range.value) - 1), true);
        decrease.setAttribute('aria-label', `${label}减少1`);
        const increase = button('＋1', () => change(Number(range.value) + 1), true);
        increase.setAttribute('aria-label', `${label}增加1`);
        controls.appendChild(labelNode);
        const actions = node('div', '', 'moyu-diagram-stepper');
        actions.appendChild(decrease); actions.appendChild(output); actions.appendChild(increase);
        controls.appendChild(actions); parent.appendChild(controls);
        change(initial);
    }

    function diagram(block) {
        const box = node('section', '', 'moyu-diagram');
        if (block.title) box.appendChild(node('h4', block.title));
        const values = block.values || {};
        const numbers = Object.values(values);
        if (!numbers.length || numbers.some((value) => !Number.isSafeInteger(value) || value < 0)) return box;
        const drawing = node('div', '', 'moyu-bars');
        const status = node('p', '', 'moyu-diagram-status'); status.setAttribute('aria-live', 'polite');
        if (block.kind === 'transfer' && values.first + values.second > 0) {
            box.appendChild(node('p', `总人数 ${values.first + values.second}，从 A 转到 B。`, 'moyu-note'));
            box.appendChild(drawing); box.appendChild(status);
            slider(box, '转到 B 的人数', values.first, 0, (count) => {
                drawing.replaceChildren();
                const first = values.first - count, second = values.second + count;
                bar(drawing, 'A', first, values.first + values.second);
                bar(drawing, 'B', second, values.first + values.second, true);
                status.textContent = `转 ${count} 人后，A ${first} 人，B ${second} 人。${first === second ? '两边相等，还没有满足 A 少于 B。' : first < second ? `A 比 B 少 ${second - first} 人，满足 A 少于 B。` : `A 比 B 多 ${first - second} 人。`}`;
            });
            box.appendChild(node('p', '每转 1 人，A 少 1 人，B 多 1 人，总人数不变。比较两边人数，看看何时 A 少于 B。', 'moyu-note'));
        } else if (block.kind === 'age' && values.older >= values.younger && values.multiple > 0) {
            const maxYears = Math.max(20, values.years || 0);
            box.appendChild(node('p', `两人年龄差始终是 ${values.older - values.younger} 岁。`, 'moyu-note'));
            box.appendChild(drawing); box.appendChild(status);
            slider(box, '经过的年数', maxYears, 0, (years) => {
                drawing.replaceChildren();
                const older = values.older + years, younger = values.younger + years;
                bar(drawing, '爸爸', older, values.older + maxYears);
                bar(drawing, '小明', younger, values.older + maxYears, true);
                status.textContent = `${years} 年后，爸爸 ${older} 岁，小明 ${younger} 岁，年龄差仍是 ${older - younger} 岁。${older === younger * values.multiple ? `爸爸的年龄正好是小明的 ${values.multiple} 倍。` : `此时还不满足爸爸的年龄是小明的 ${values.multiple} 倍。`}`;
            });
        } else if (block.kind === 'division' && values.divisor > 0 && values.large > 0) {
            for (const [amount, quotient] of [[values.small, values.quotient_small], [values.large, values.quotient_large]]) {
                const row = node('div', '', 'moyu-division-row');
                row.appendChild(node('p', `${amount} ÷ ${values.divisor} = ${quotient} … ${values.remainder}`, 'moyu-equation'));
                const strip = node('div', '', 'moyu-division-strip');
                for (let i = 0; i < Math.min(quotient, 40); i += 1) strip.appendChild(node('span', values.divisor, 'moyu-division-group'));
                strip.appendChild(node('span', `余 ${values.remainder}`, 'moyu-division-remainder'));
                row.appendChild(strip); box.appendChild(row);
            }
            box.appendChild(node('p', `两个数都留下 ${values.remainder}。多出来的 ${values.large - values.small}，是 ${values.quotient_large - values.quotient_small} 个 ${values.divisor}。`, 'moyu-note'));
        }
        return box;
    }

    function passage(block) {
        const section = node('section', '', 'moyu-passage');
        if (block.title) section.appendChild(node('h4', block.title));
        const parts = node('div');
        section.appendChild(parts);
        function addPart(part) {
            const row = details('');
            row.className = 'moyu-part';
            row.querySelector('summary').append(node('strong', part.label), node('span', part.text));
            row.appendChild(node('p', part.note, 'moyu-annotation'));
            parts.appendChild(row);
            return row;
        }
        if (block.progressive) {
            parts.setAttribute('aria-live', 'polite');
            addPart(block.parts[0]);
            const next = button('看下一个镜头', () => {
                const added = addPart(block.parts[parts.children.length]);
                added.querySelector('summary').focus({ preventScroll: true });
                update();
            }, true);
            const update = () => {
                next.hidden = parts.children.length === block.parts.length;
                next.textContent = `看下一个镜头（${parts.children.length}/${block.parts.length}）`;
            };
            section.appendChild(next);
            update();
        } else {
            block.parts.forEach(addPart);
        }
        return section;
    }

    function composition(block) {
        const user = portal.getSession().username;
        const key = `moyu-draft:${subject}:${encodeURIComponent(user)}:${course.id}:${course.lessons[lessonIndex].id}`;
        if (!answers.has(key)) {
            let initial = {};
            try { initial = JSON.parse(localStorage.getItem(key)) || {}; } catch (_) { /* Use the session copy. */ }
            const drafts = block.topics.map(({ id }) => {
                const item = initial.drafts?.[id];
                return {
                    text: typeof item?.text === 'string' ? item.text : '',
                    checks: block.checklist.map((_, i) => item?.checks?.[i] === true),
                };
            });
            answers.set(key, { selected: initial.selected, drafts, failed: false });
        }
        const state = answers.get(key);
        const section = node('section', '', 'moyu-composition');
        const topics = node('div', '', 'moyu-topics');
        topics.setAttribute('role', 'group');
        topics.setAttribute('aria-label', '练笔选题');
        const editor = node('div', '', 'moyu-editor');
        const status = node('p', '', 'moyu-note');
        status.setAttribute('role', 'status');
        const target = `${block.minimum_han}～${block.maximum_han} 字`;
        section.append(node('h4', block.label || `选一个题目，写 ${target}`));
        if (block.topics.length > 1) section.append(topics);
        section.append(editor);

        function showStatus() {
            const any = state.drafts.some((item) => item.text || item.checks.some(Boolean));
            status.textContent = state.failed ? '本机保存失败，请先复制正文。' : any ? '草稿已保存在本机' : '草稿仅保存在本机';
            status.classList.toggle('moyu-warning', state.failed);
        }
        function save() {
            const drafts = Object.fromEntries(block.topics.map(({ id }, i) => [id, state.drafts[i]]));
            try {
                localStorage.setItem(key, JSON.stringify({ selected: state.selected, drafts }));
                state.failed = false;
            } catch (_) { state.failed = true; }
            showStatus();
        }
        function select(index) {
            const topic = block.topics[index];
            state.selected = topic.id;
            Array.from(topics.children).forEach((item, i) => item.setAttribute('aria-pressed', String(i === index)));
            const draft = state.drafts[index];
            const text = node('textarea');
            text.rows = 8;
            text.value = draft.text;
            text.placeholder = '从遇到麻烦的那一秒写起……';
            text.setAttribute('aria-label', topic.title + '正文');
            const count = node('strong', '', 'moyu-count');
            const stats = node('div', '', 'moyu-stats');
            stats.append(count, status);
            const reminder = node('p', '', 'moyu-reminder');
            function update() {
                const total = draft.text.match(/\p{Script=Han}/gu)?.length || 0;
                const delta = total < block.minimum_han ? `还差 ${block.minimum_han - total} 字`
                    : total > block.maximum_han ? `超出 ${total - block.maximum_han} 字` : '字数合适';
                count.textContent = `${total} 字 · ${delta}（只计汉字）`;
                count.classList.toggle('moyu-warning', total > block.maximum_han);
                const found = block.avoid.filter((word) => draft.text.includes(word));
                reminder.classList.toggle('moyu-warning', !!found.length);
                reminder.textContent = found.length ? `试着把“${found.join('”“')}”换成具体的动作或感觉。`
                    : `用动作和感觉代替这些词：${block.avoid.join('、')}。`;
            }
            text.addEventListener('input', () => {
                draft.text = text.value;
                update();
                save();
            });
            const review = node('fieldset', '', 'moyu-review');
            review.appendChild(node('legend', '写完读一读，给自己打勾'));
            block.checklist.forEach((rule, i) => {
                const label = node('label');
                const check = node('input');
                check.type = 'checkbox';
                check.checked = draft.checks[i];
                check.addEventListener('change', () => { draft.checks[i] = check.checked; save(); });
                label.append(check, node('span', rule));
                review.appendChild(label);
            });
            editor.replaceChildren(node('p', topic.prompt, 'moyu-prompt'), text, stats, reminder, review);
            update();
            showStatus();
        }
        block.topics.forEach((topic, index) => {
            const option = button(topic.title, () => { select(index); save(); }, true);
            option.setAttribute('aria-pressed', 'false');
            topics.appendChild(option);
        });
        const selected = block.topics.findIndex((topic) => topic.id === state.selected);
        if (selected !== -1 || block.topics.length === 1) select(selected === -1 ? 0 : selected);
        return section;
    }

    function renderBlock(block) {
        let content;
        if (block.type === 'diagram') content = diagram(block);
        else if (block.type === 'passage') content = passage(block);
        else if (block.type === 'composition') content = composition(block);
        else if (block.type === 'table') {
            content = node('div', '', 'moyu-table-wrap');
            const table = node('table', '', 'moyu-table');
            const head = node('thead'), header = node('tr');
            for (const text of block.headers || []) { const cell = node('th', text); cell.setAttribute('scope', 'col'); header.appendChild(cell); }
            head.appendChild(header); table.appendChild(head);
            const body = node('tbody');
            for (const values of block.rows || []) { const row = node('tr'); for (const text of values) row.appendChild(node('td', text)); body.appendChild(row); }
            table.appendChild(body); content.appendChild(table);
        } else if (block.type === 'bullets') {
            content = node('div', '', 'moyu-text-block');
            if (block.title) content.appendChild(node('h4', block.title));
            content.appendChild(list(block.items));
        }
        else {
            content = node('div', '', block.type === 'callout' ? 'moyu-callout' : 'moyu-text-block');
            if (block.title && !block.reveal) content.appendChild(node('h4', block.title));
            if (block.text) content.appendChild(node('p', block.text, block.type === 'equation' ? 'moyu-equation' : ''));
            if (block.items?.length) content.appendChild(list(block.items));
        }
        if (block.reveal) {
            const reveal = details(block.title || '查看推导');
            reveal.appendChild(content);
            return reveal;
        }
        return content;
    }

    function normalize(value, unit) {
        let text = String(value || '').normalize('NFKC').replace(/\s+/gu, '').replace(/，/gu, ',');
        if (unit && text.endsWith(unit)) text = text.slice(0, -unit.length);
        if (/^[+-]?\d{1,3}(?:,\d{3})+(?:\.0+)?$/u.test(text)) text = text.replace(/,/gu, '');
        const integer = text.match(/^([+-]?)(\d+)(?:\.0+)?$/u);
        if (integer) {
            const digits = integer[2].replace(/^0+(?=\d)/u, '');
            return `${integer[1] === '-' && digits !== '0' ? '-' : ''}${digits}`;
        }
        return text;
    }

    function questionCard(question, position) {
        const section = node('section', '', 'moyu-question');
        if (!question.choices) section.appendChild(node('span', `想一想 ${position + 1}`, 'eyebrow'));
        section.appendChild(node('h4', question.prompt));
        const hints = details('给我一点提示');
        if (question.hints?.length) {
            hints.appendChild(list(question.hints, 'ol'));
            if (!question.choices) section.appendChild(hints);
        }
        const key = `${course.id}:${course.lessons[lessonIndex].id}:${question.id}`;
        if (!answers.has(key)) answers.set(key, {});
        const saved = answers.get(key), inputs = [];
        const form = node('form', '', 'moyu-answer-form');
        for (const field of question.fields || []) {
            const label = node('label', field.label, 'moyu-answer-label');
            const row = node('span', '', 'moyu-answer-input-row');
            const input = node('input');
            input.type = 'text'; input.inputMode = 'decimal'; input.autocomplete = 'off'; input.maxLength = 80;
            input.value = saved[field.id] || '';
            input.setAttribute('aria-label', field.label);
            input.addEventListener('input', () => { saved[field.id] = input.value; input.removeAttribute('aria-invalid'); feedback.textContent = ''; });
            row.appendChild(input); if (field.unit) row.appendChild(node('span', field.unit));
            label.appendChild(row); form.appendChild(label); inputs.push({ input, field });
        }
        const feedback = node('p', '', 'moyu-answer-feedback'); feedback.setAttribute('role', 'status'); feedback.setAttribute('aria-live', 'polite');
        if (question.choices) {
            const choices = node('div', '', 'moyu-choices');
            choices.setAttribute('role', 'group');
            choices.setAttribute('aria-label', question.prompt);
            const select = (index) => {
                saved.choice = index;
                Array.from(choices.children).forEach((item, i) => item.setAttribute('aria-pressed', String(i === index)));
                feedback.textContent = question.choices[index].feedback;
            };
            question.choices.forEach((choice, index) => {
                const item = button('', () => {
                    select(index);
                    feedback.scrollIntoView?.({ block: 'nearest' });
                });
                item.className = 'moyu-choice';
                item.setAttribute('aria-pressed', 'false');
                item.append(node('strong', String.fromCharCode(65 + index)), node('span', choice.text));
                choices.appendChild(item);
            });
            if (question.choices[saved.choice]) select(saved.choice);
            section.append(choices, feedback);
            if (question.hints?.length) section.appendChild(hints);
        }
        if (inputs.length) {
            const check = button('核对答案', () => {}); check.type = 'submit';
            form.appendChild(check);
            form.addEventListener('submit', (event) => {
                event.preventDefault();
                if (!inputs.every(({ input }) => input.value.trim())) { feedback.textContent = '先填写每个答题栏，再核对。'; return; }
                let correct = 0;
                for (const { input, field } of inputs) {
                    const accepted = [field.answer, ...(field.accepted_answers || [])].map((value) => normalize(value, field.unit));
                    const matches = accepted.includes(normalize(input.value, field.unit));
                    input.setAttribute('aria-invalid', String(!matches));
                    if (matches) correct += 1;
                }
                feedback.textContent = correct === inputs.length ? '都答对了！再用自己的话说说为什么。' : `答对 ${correct} / ${inputs.length} 个答题栏。想一想，也可以打开提示或参考解析。`;
            });
            section.appendChild(form); section.appendChild(feedback);
        }
        const solution = details('查看参考解析');
        if (inputs.length) solution.appendChild(list(inputs.map(({ field }) => `${field.label}：${field.answer}${field.unit || ''}`)));
        solution.appendChild(list(question.explanation, 'ol'));
        section.appendChild(solution);
        return section;
    }

    function renderLesson(focus = false) {
        if (!course) return;
        el('moyu-outline-toggle').setAttribute('aria-expanded', 'false');
        const lesson = course.lessons[lessonIndex];
        const outline = el('moyu-lesson-list'); outline.replaceChildren();
        course.lessons.forEach((item, index) => {
            const trigger = button(`${String(index + 1).padStart(2, '0')}  ${item.title}`, () => { lessonIndex = index; renderLesson(true); }, true);
            trigger.setAttribute('aria-current', index === lessonIndex ? 'step' : 'false');
            outline.appendChild(trigger);
        });
        el('moyu-lesson-position').textContent = `第 ${lessonIndex + 1} / ${course.lessons.length} 节`;
        el('moyu-lesson-source').textContent = `课件第 ${(lesson.source_slides || []).join('、')} 页`;
        el('moyu-lesson-title').textContent = lesson.title;
        const content = el('moyu-lesson-content'); content.replaceChildren();
        if (lessonIndex === 0 && course.goals?.length) {
            const goals = details('这节课会学到什么'); goals.appendChild(list(course.goals)); content.appendChild(goals);
        }
        if (lesson.intro) content.appendChild(node('p', lesson.intro, 'moyu-lesson-intro'));
        for (const block of lesson.blocks || []) content.appendChild(renderBlock(block));
        (lesson.questions || []).forEach((question, index) => content.appendChild(questionCard(question, index)));
        if (lesson.takeaways?.length) { const takeaway = node('aside', '', 'moyu-takeaway'); takeaway.appendChild(node('h4', '这一节记住什么')); takeaway.appendChild(list(lesson.takeaways)); content.appendChild(takeaway); }
        el('moyu-prev').disabled = lessonIndex === 0;
        el('moyu-next').textContent = lessonIndex === course.lessons.length - 1 ? '完成本课，返回目录' : '下一节';
        if (focus) {
            el('moyu-lesson-title').focus({ preventScroll: true });
            el('moyu-reader').scrollIntoView?.({ behavior: chinese ? 'instant' : 'smooth', block: 'start' });
        }
    }

    function leaveView() { visible = false; generation += 1; }
    function reset() {
        leaveView(); courses = null; answers = new Map();
        home(); message();
        el('moyu-course-list').replaceChildren(); el('moyu-course-count').textContent = '';
        el('moyu-course-title').textContent = ''; el('moyu-course-source').textContent = '';
    }
    el('moyu-outline-toggle').addEventListener('click', () => {
        const toggle = el('moyu-outline-toggle');
        toggle.setAttribute('aria-expanded', String(toggle.getAttribute('aria-expanded') !== 'true'));
    });
    el('moyu-back').addEventListener('click', () => { generation += 1; home(true); message(); });
    el('moyu-prev').addEventListener('click', () => { if (course && lessonIndex > 0) { lessonIndex -= 1; renderLesson(true); } });
    el('moyu-next').addEventListener('click', () => {
        if (!course) return;
        if (lessonIndex < course.lessons.length - 1) {
            lessonIndex += 1;
            renderLesson(true);
        } else {
            home(true);
            message(chinese ? '本课已读完。' : '本课已读完。可以再选一个小节复习，也可以回到考卷练一练。');
        }
    });
    el('moyu-retry').addEventListener('click', () => { if (retryCourse) return openCourse(retryCourse); visible = false; return open(); });
    window.subjectMoyu = { open, reset, leaveView, openCourse };
})();
