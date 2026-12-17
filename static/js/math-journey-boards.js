(() => {
    'use strict';

    // Boards keep the student's construction visible when the explanation appears.
    window.mathJourneyBoards = function mount(step, board, { node, button, icon, changed, review = false }) {
        board.className = 'mj-board mj-' + step.kind;
        function live() {
            const label = node('div', 'mj-reading');
            label.setAttribute('role', 'status');
            board.appendChild(label);
            return label;
        }

        function adjustable({ min, max, start, by = 1, title, draw, describe, slider = false }) {
            const controls = node('div', 'mj-controls');
            const minus = button('', 'mj-square', () => update(value - by), 'Minus');
            const plus = button('', 'mj-square', () => update(value + by), 'Plus');
            const center = node(slider ? 'input' : 'span', 'mj-control-value');
            if (slider) {
                center.type = 'range';
                center.min = min;
                center.max = max;
                center.step = by;
                center.setAttribute('aria-label', title);
                center.addEventListener('input', () => update(Number(center.value)));
            }
            for (const [key, text] of [[minus, '减少'], [plus, '增加']]) {
                key.title = `${text}${title}（${by}）`;
                key.setAttribute('aria-label', key.title);
            }
            controls.append(minus, center, plus);
            board.appendChild(controls);
            let value;
            function update(next) {
                value = Math.max(min, Math.min(next, max));
                minus.disabled = value <= min;
                plus.disabled = value >= max;
                if (slider) {
                    center.value = value;
                    center.setAttribute('aria-valuetext', describe(value));
                } else center.textContent = describe(value);
                draw(value);
                changed();
            }
            update(review ? step.goal : start);
            return { update, read: () => value };
        }

        function drag(surface, set) {
            function point(event) {
                const rect = surface.getBoundingClientRect();
                set((event.clientX - rect.left) / rect.width, (event.clientY - rect.top) / rect.height);
            }
            surface.classList.add('mj-hands-on');
            surface.addEventListener('pointerdown', event => {
                if (!event.isPrimary || event.button !== 0 || board.disabled) return;
                surface.setPointerCapture(event.pointerId);
                point(event);
            });
            surface.addEventListener('pointermove', event => {
                if (surface.hasPointerCapture(event.pointerId) && !board.disabled) point(event);
            });
        }

        function split() {
            const { rows, cols } = step;
            const grid = node('div', 'mj-array');
            grid.style.setProperty('--columns', cols);
            grid.setAttribute('aria-hidden', 'true');
            for (let i = 0; i < rows * cols; i++) grid.appendChild(node('i'));
            const cutter = node('div', 'mj-cutter');
            const tray = node('div', 'mj-tray');
            tray.append(grid, cutter);
            board.appendChild(tray);
            const readout = live();
            const { read, update } = adjustable({
                min: 1, max: cols - 1, start: 5, title: '左边每排的灯泡数', slider: true,
                describe: n => `左侧每排 ${n} 只，右侧每排 ${cols - n} 只`,
                draw(n) {
                    [...grid.children].forEach((cell, i) => cell.classList.toggle('gold', i % cols < n));
                    cutter.style.left = `${100 * n / cols}%`;
                    readout.textContent = `${rows} × ${n} ＋ ${rows} × ${cols - n} ＝ ${rows * cols} 只`;
                },
            });
            drag(tray, x => update(Math.round(x * cols)));
            return () => read() === step.goal ? '' : step.check(read());
        }

        function choose() {
            let active;
            step.options.forEach(({ label }, i) => {
                const choice = button(label, 'mj-choice', () => {
                    active = i;
                    [...board.children].forEach((option, j) => option.setAttribute('aria-pressed', String(i === j)));
                    changed();
                });
                choice.setAttribute('aria-pressed', 'false');
                choice.prepend(node('strong', '', 'ABC'[i]));
                board.appendChild(choice);
            });
            return () => active == null ? '先选一个你赞同的说法。' : step.options[active].miss || '';
        }

        function solve() {
            const boxes = step.fields.map(({ name, answer, unit }) => {
                const row = node('div', 'mj-field');
                const entry = node('div', 'mj-numbers');
                const fraction = Array.isArray(answer);
                const fields = (fraction ? ['分子', '分母'] : ['']).map(part => {
                    const input = node('input');
                    input.type = 'text';
                    input.inputMode = 'numeric';
                    input.autocomplete = 'off';
                    input.maxLength = 9;
                    input.setAttribute('aria-label', name + part + unit);
                    input.addEventListener('input', () => {
                        row.classList.remove('miss');
                        changed();
                    });
                    if (part === '分母') entry.appendChild(node('span', '', '/'));
                    entry.appendChild(input);
                    return input;
                });
                row.append(node('span', '', name), entry, node('span', '', unit));
                board.appendChild(row);
                return { row, fields };
            });
            return () => {
                for (const [i, { row, fields }] of boxes.entries()) {
                    const { name, answer, miss } = step.fields[i];
                    const values = fields.map(input => input.value.normalize('NFKC').trim());
                    const [num, den] = values.map(Number);
                    let problem = '';
                    if (!values.every(value => /^[0-9]{1,9}$/.test(value))) problem = `“${name}”每一格都需要填整数。`;
                    else if (den === 0) problem = '分母表示平均分成的份数，不能是 0。';
                    else if (Array.isArray(answer) ? num * answer[1] !== den * answer[0] : num !== answer) problem = `${name}这一项再想想。${miss}`;
                    row.classList.toggle('miss', !!problem);
                    if (problem) return problem;
                }
                return '';
            };
        }

        function water() {
            const station = node('div', 'mj-pump');
            const tank = node('div', 'mj-tank');
            const fill = node('div');
            tank.appendChild(fill);
            const cups = node('div', 'mj-cups');
            station.append(tank, cups);
            board.appendChild(station);
            const readout = live();
            let amount = 0;
            const sizes = [1000, 250, 50];
            for (const size of sizes) {
                const row = node('div');
                const text = size === 1000 ? '1 升' : `${size} 毫升`;
                const take = button('', 'mj-square', () => update(amount - size), 'Minus');
                const pour = button('', 'mj-square', () => update(amount + size), 'Plus');
                take.title = '舀出 ' + text;
                pour.title = '倒入 ' + text;
                for (const key of [take, pour]) key.setAttribute('aria-label', key.title);
                row.append(take, node('span', '', text), pour);
                cups.appendChild(row);
            }
            function update(n) {
                amount = n;
                fill.style.height = `${n / 30}%`;
                [...cups.children].forEach((row, i) => {
                    row.children[0].disabled = n < sizes[i];
                    row.children[2].disabled = n + sizes[i] > 3000;
                });
                readout.textContent = `水箱里有 ${n} 毫升`;
                changed();
            }
            update(review ? step.goal : 0);
            return () => amount === step.goal ? '' : step.check(amount);
        }

        function tiles() {
            const flags = step.kind === 'flags';
            const grid = node('div', flags ? 'mj-fabric' : 'mj-coins');
            grid.style.setProperty('--across', flags ? step.count : step.count / 2);
            board.appendChild(grid);
            const readout = live();
            let count = review ? step.goal : 0;
            function render() {
                const unit = step.batteries ? '节' : '元';
                [...grid.children].forEach((cell, i) => {
                    const on = cell.getAttribute('aria-pressed') === 'true';
                    if (flags) {
                        const color = i < step.base ? '蓝色' : on ? '金色' : '白色';
                        cell.setAttribute('aria-label', `第 ${i + 1} 条，${color}`);
                    } else {
                        cell.textContent = on ? '5' : '1';
                        cell.setAttribute('aria-label', `第 ${i + 1} ${step.batteries ? '盒' : '枚'}，${cell.textContent} ${unit}`);
                    }
                });
                readout.textContent = flags ? `蓝色 ${step.base} 条 · 金色 ${count} 条 · 共 ${step.count} 条`
                    : `${step.count - count} × 1 ＋ ${count} × 5 ＝ ${step.count + count * 4} ${unit}`;
                changed();
            }
            for (let i = 0; i < step.count; i++) {
                const cell = button('', '', () => {
                    const wasOn = cell.getAttribute('aria-pressed') === 'true';
                    count += wasOn ? -1 : 1;
                    cell.setAttribute('aria-pressed', String(!wasOn));
                    render();
                });
                if (i < step.base) {
                    cell.disabled = true;
                    cell.className = 'fixed';
                } else cell.setAttribute('aria-pressed', String(i < (step.base || 0) + count));
                grid.appendChild(cell);
            }
            render();
            return () => count === step.goal ? '' : step.check(count);
        }

        function angle() {
            const svg = (tag, attrs) => {
                const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
                for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
                return el;
            };
            const arc = svg('svg', { viewBox: '0 0 360 190', 'aria-hidden': 'true', class: 'mj-dial' });
            const point = (degrees, r) => {
                const rad = degrees * Math.PI / 180;
                return [180 + r * Math.cos(rad), 174 - r * Math.sin(rad)];
            };
            const blue = svg('path', { fill: '#36b6ea', stroke: '#087eaf' });
            const gold = svg('path', { fill: '#ffbc30', stroke: '#af6000' });
            arc.append(blue, gold);
            for (let d = 0; d <= 180; d += 5) {
                const [x, y] = point(d, 169), [x2, y2] = point(d, d % 30 ? 163 : 157);
                arc.appendChild(svg('line', { x1: x, y1: y, x2, y2, stroke: '#285e74', 'stroke-width': 1.5 }));
                if (d % 30 === 0) {
                    const [tx, ty] = point(d, 144);
                    const label = svg('text', { x: tx, y: Math.min(ty + 4, 165), 'text-anchor': 'middle', fill: '#143b50' });
                    label.textContent = d + '°';
                    arc.appendChild(label);
                }
            }
            arc.appendChild(svg('path', { d: 'M11 174H349', stroke: '#285e74', 'stroke-width': 2 }));
            arc.appendChild(svg('circle', { cx: 180, cy: 174, r: 6, fill: '#183a51' }));
            board.appendChild(arc);
            let radius = 122, degrees;
            const readout = live();
            function draw(n) {
                degrees = n;
                const sector = (start, end) => `M180,174 L${point(start, radius)} A${radius},${radius} 0 0 0 ${point(end, radius)} Z`;
                blue.setAttribute('d', sector(180 - step.known, 180));
                gold.setAttribute('d', sector(0, n));
                readout.textContent = `蓝光 ${step.known}° · 金光 ${n}°`;
            }
            const { update } = adjustable({ min: 0, max: 180, by: 5, start: 35, slider: true,
                title: '金光角度', describe: n => n + '°', draw });
            drag(arc, (x, y) => {
                const radians = Math.atan2(Math.max(0, 174 - y * 190), x * 360 - 180);
                update(5 * Math.round(radians * 36 / Math.PI));
            });
            const toggle = button('缩短光束', 'mj-link', () => {
                radius = radius === 122 ? 74 : 122;
                toggle.textContent = radius === 122 ? '缩短光束' : '伸长光束';
                draw(degrees);
            });
            board.appendChild(toggle);
            return () => degrees === step.goal ? '' : step.check(degrees);
        }

        function sail() {
            const names = window.mathJourneyLevels.directions;
            const vectors = [[0,-1], [1,-1], [1,0], [1,1], [0,1], [-1,1], [-1,0], [-1,-1]];
            const move = ([x,y], dir) => [x + vectors[dir][0], y + vectors[dir][1]];
            const index = ([x, y]) => y * 3 + x;
            const flag = move(step.start, step.course[0]), target = move(flag, step.course[1]);
            const tracks = [step.start], chart = node('div', 'mj-chart'), pad = node('div', 'mj-compass');
            if (review) tracks.push(flag, target);
            const sea = node('div', 'mj-sea');
            chart.setAttribute('aria-hidden', 'true');
            for (let i = 0; i < 9; i++) {
                const cell = node('div');
                if (index(step.start) === i) cell.appendChild(node('span', '', '码头'));
                if (index(flag) === i) cell.appendChild(node('span', '', '旗子'));
                if (index(target) === i) cell.appendChild(node('span', '', '灯塔'));
                chart.appendChild(cell);
            }
            const boat = icon('Ship');
            boat.classList.add('mj-vessel');
            const directionButtons = [];
            for (const dir of [7,0,1,6,null,2,5,4,3]) {
                if (dir === null) {
                    const undo = button('', 'mj-undo', () => {
                        if (tracks.length > 1) tracks.pop();
                        render();
                    }, 'Undo2');
                    undo.title = '撤回一步';
                    undo.setAttribute('aria-label', undo.title);
                    pad.appendChild(undo);
                    continue;
                }
                const key = button(names[dir], '', () => {
                    tracks.push(move(tracks.at(-1), dir));
                    render();
                });
                key.dataset.direction = dir;
                pad.appendChild(key);
                directionButtons[dir] = key;
            }
            sea.append(chart, pad);
            board.appendChild(sea);
            const readout = live();
            const place = ([x,y]) => `第 ${y + 1} 行第 ${x + 1} 列`;
            const accessible = node('span', 'mj-sr', `上北下南，左西右东。旗子在${place(flag)}，灯塔在${place(target)}。`);
            board.appendChild(accessible);
            function render() {
                const pos = tracks.at(-1);
                [...chart.children].forEach((cell, i) => cell.classList.toggle('sailed', tracks.some(p => index(p) === i)));
                chart.children[index(pos)].appendChild(boat);
                directionButtons.forEach((key, dir) => {
                    key.disabled = tracks.length === 3 || move(pos, dir).some(n => n < 0 || n > 2);
                });
                pad.children[4].disabled = tracks.length === 1;
                readout.textContent = `上北下南，左西右东 · 已走 ${tracks.length - 1} 步`;
                readout.appendChild(node('span', 'mj-sr', `船在${place(pos)}`));
                changed();
            }
            render();
            return () => {
                if (tracks.length === 1) return '先找船和旗子，行和列都不同就要斜着走。';
                if (index(tracks[1]) !== index(flag)) return '第一步没拿到旗子。撤回到码头，看看旗子在船的哪一边。';
                if (tracks.length === 2) return '拿到旗子了！从旗子看，灯塔在什么方向？';
                return index(tracks[2]) === index(target) ? '' : '旗子已经到手。撤回一步，从旗子的位置重新看灯塔。';
            };
        }

        function pack() {
            const { seats, people, cargo } = step;
            const fleet = node('div', 'mj-fleet');
            fleet.setAttribute('aria-hidden', 'true');
            const max = step.goal + 1;
            for (let i = 0; i < max; i++) {
                const ship = node('div', 'mj-boat');
                ship.style.setProperty('--across', Math.ceil(seats / 2));
                for (let j = 0; j < seats; j++) {
                    ship.appendChild(node('i', i * seats + j < people ? 'occupied' : ''));
                }
                fleet.appendChild(ship);
            }
            board.appendChild(fleet);
            const readout = live(), unit = cargo ? '盏' : '人';
            const { read } = adjustable({
                min: 1, max, start: 2, title: '船数', describe: n => `${n} 条船`,
                draw(n) {
                    [...fleet.children].forEach((ship, i) => ship.classList.toggle('absent', i >= n));
                    const aboard = Math.min(people, n * seats);
                    readout.textContent = `船上 ${aboard} ${unit} · 岸上 ${people - aboard} ${unit} · 空位 ${seats * n - aboard} 个`;
                },
            });
            return () => read() === step.goal ? '' : step.check(read());
        }

        function round() {
            const lo = step.low * 10000, hi = lo + 10000;
            const line = node('div', 'mj-scale');
            const pointer = node('strong');
            line.append(node('span', '', `${step.low} 万`), pointer, node('span', '', `${step.low + 1} 万`));
            board.appendChild(line);
            const readout = live();
            const { read, update } = adjustable({
                min: lo, max: hi, start: lo + 2000, by: 100, slider: true,
                title: '潮汐读数', describe: n => `读数 ${n}`,
                draw(n) {
                    pointer.textContent = n;
                    pointer.style.left = `${(n - lo) / 100}%`;
                    readout.textContent = `距左端 ${n - lo} · 距右端 ${hi - n}`;
                },
            });
            drag(line, x => update(lo + 100 * Math.round(x * 100)));
            return () => read() === step.goal ? '' : step.check(read());
        }

        function teams() {
            const { a, b } = step;
            const rows = ['甲', '乙'].map(name => {
                const row = node('div', 'mj-team');
                row.append(node('b', '', name), node('div'), node('strong'));
                board.appendChild(row);
                return row;
            });
            const readout = live();
            const { read } = adjustable({
                min: 0, max: a, start: 0, title: '转队人数', describe: n => `甲转乙 ${n} 人`,
                draw(n) {
                    const counts = [a - n, b + n], diff = counts[0] - counts[1];
                    rows.forEach((row, i) => {
                        const dots = row.children[1];
                        dots.replaceChildren();
                        for (let j = 0; j < counts[i]; j++) dots.appendChild(node('i'));
                        row.children[2].textContent = counts[i] + ' 人';
                    });
                    readout.textContent = diff === 0 ? '两队人数相等' : `${diff > 0 ? '甲比乙' : '乙比甲'}多 ${Math.abs(diff)} 人`;
                },
            });
            return () => read() === step.goal ? '' : step.check(read());
        }

        return { split, sail, pack, round, teams, water, flags: tiles, angle, market: tiles, choose, solve }[step.kind]();
    };
})();
