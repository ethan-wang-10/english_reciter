// All markup in this module is original artwork made from fixed shapes and
// numeric coordinates. No account, network or saved text enters the SVG.
const repeat = (count, draw) => Array.from({ length: count }, (_, i) => draw(i)).join('');

const skyline = `
<defs>
    <linearGradient id="sh-sky" x2="0" y2="1">
        <stop stop-color="#79d9fb"/><stop offset="1" stop-color="#fff4cc"/>
    </linearGradient>
    <linearGradient id="sh-tower">
        <stop stop-color="#558bb1"/><stop offset=".5" stop-color="#a9e5ed"/><stop offset="1" stop-color="#4180a8"/>
    </linearGradient>
    <pattern id="sh-windows" width="9" height="8" patternUnits="userSpaceOnUse">
        <rect width="5" height="4" rx="1" fill="#d2fcff" opacity=".6"/>
    </pattern>
    <g id="sh-cloud" fill="#fff">
        <path d="M1 26a13 13 0 0 1 15-14 18 18 0 0 1 35 2 11 11 0 0 1 15 12Z"/>
    </g>
    <g id="sh-tree">
        <path d="M0 3v35" stroke="#926449" stroke-width="7"/>
        <path fill="#219d77" d="M0-36C-16-36-26-13-26 4a26 23 0 1 0 52 0C26-13 16-36 0-36Z"/>
        <path fill="#75ce72" d="M4-35C-3-35-6-23-3-17Q-17-17-19 0C-39-1-16-44 4-35Z"/>
        <path d="M0 18V-7m0 17 11-9M0 4l-8-9" stroke="#13795c" stroke-width="3" stroke-linecap="round" fill="none"/>
    </g>
</defs>
<rect width="480" height="160" fill="url(#sh-sky)"/>
<circle id="sh-sun" cx="397" cy="45" r="25" fill="#ffe867"/>
<g id="sh-clouds">
    <use href="#sh-cloud" transform="translate(48 10) scale(1.25)"/>
    <use href="#sh-cloud" transform="translate(224 22) scale(.68)" opacity=".75"/>
    <use href="#sh-cloud" transform="translate(366 39) scale(.9)"/>
</g>
<g fill="#9ecad6">
    ${repeat(24, i => `<rect x="${i * 21 - 7}" y="${80 + (i * 17) % 31}" width="19" height="49" rx="2"/>`)}
</g>
<g fill="#68abc2">
    ${[[7,74,29],[44,58,22],[68,83,28],[91,72,21],[128,94,40],[210,70,25],[235,90,46],[252,59,21],[379,80,25],[404,74,23],[435,69,28],[459,87,32]]
        .map(([x,y,w]) => `<rect x="${x}" y="${y}" width="${w}" height="${132-y}" rx="3"/><rect x="${x}" y="${y+4}" width="${w-4}" height="${120-y}" fill="url(#sh-windows)"/>`).join('')}
</g>
<!-- Shanghai Tower, World Financial Center and Jin Mao -->
<path fill="url(#sh-tower)" d="M316 129Q332 70 325 17L346 9Q358 77 354 129Z"/>
<path fill="none" stroke="#d2f8fd" stroke-width="3" d="M326 18Q351 62 342 127M328 19l17-6"/>
<path fill="#4383ad" fill-rule="evenodd" d="M276 129L284 36H308L317 129ZM289 42L292 53H301L304 42Z"/>
<path fill="#91cbd9" d="M286 57h17l-15 70h-11Z"/>
<path fill="url(#sh-tower)" d="M351 129V86h4V73h3V61h3V51h5V36h2v15h5v10h3v12h3v13h4v43Z"/>
<path stroke="#497ca6" stroke-width="2" d="M359 72h16m-17 6h19m-21 6h22m-24 7h27m-27 7h27m-27 7h27"/>
<!-- Oriental Pearl -->
<g stroke="#546f97" stroke-linecap="round">
    <path d="M181 6V62" stroke-width="3"/>
    <path d="M158 132l19-44V44m8 0v44l19 44m-23-47v45" stroke-width="6"/>
    <path d="M181 16v18" stroke="#e65770" stroke-width="3"/>
</g>
<g fill="#f96f7f" stroke="#af4469" stroke-width="2">
    <circle cx="181" cy="32" r="4"/><circle cx="181" cy="54" r="12"/><circle cx="181" cy="96" r="21"/>
</g>
<path stroke="#843c69" stroke-width="5" d="M168 55h26m-36 42h46"/>
<path stroke="#ffd4b9" stroke-width="4" fill="none" stroke-linecap="round" d="M175 50l4-3m-10 40q3-5 10-6"/>
<path fill="#389986" d="M0 129Q29 109 67 120T118 119T165 122T238 120T287 121T335 121T410 120T480 117V134H0Z"/>
<path fill="#49c4d9" d="M0 130h480v31H0Z"/>
<path stroke="#aff6ed" stroke-width="3" stroke-linecap="round" d="M48 144h46m29-9h29m42 12h27m32-10h44m26 15h36m45-14h57M120 153h36"/>
<g id="sh-ferry">
    <path fill="white" d="M-20 144v-8h10v-5h25v5h5v9Z"/>
    <path stroke="#317b9f" stroke-dasharray="4 3" stroke-width="4" d="M-16 140h34"/>
    <path fill="#f27157" d="M-25 144h53l-7 6h-41Z"/>
</g>
<path fill="#ffecba" d="M0 157h480v52H0Z"/>
<path fill="#f6d69f" d="M0 157h480v13H0Z"/>
<path stroke="#fbfbf5" stroke-width="4" d="M0 153h480M0 153v16${repeat(14, i => `M${i*36} 154v15`)}"/>
<use href="#sh-tree" transform="translate(12 132) scale(1.35)"/>
<use href="#sh-tree" transform="translate(468 133) scale(1.3)"/>
<path stroke="#32667e" stroke-width="5" d="M46 132v60"/>
<rect x="7" y="111" width="78" height="31" rx="7" fill="#08785f" stroke="white" stroke-width="3"/>
<text x="46" y="132" font-size="16" font-weight="800" text-anchor="middle" fill="white">上车点</text>
<path fill="#627996" d="M0 204h480v94H0Z"/>
<path stroke="#ffe9a3" stroke-width="5" stroke-dasharray="28 26" d="M0 204h480"/>
<path stroke="#fff" opacity=".75" stroke-width="3" stroke-dasharray="23 14" d="M0 249h480"/>
<path stroke="#405671" stroke-width="4" d="M0 209h480M0 294h480"/>
`;

function rider(i) {
    const coat = ['#2167d2', '#e66737', '#8058b9', '#019a80', '#e24663'][i % 5];
    const hair = i % 3 ? '#373553' : '#614032';
    return `<g>
        <ellipse cy="1" rx="12" ry="3" fill="#b48658" opacity=".42"/>
        <path stroke="#2b476a" stroke-width="4.5" stroke-linecap="round" d="M-4-10v9M4-10v9"/>
        <path stroke="${coat}" stroke-width="5" stroke-linecap="round" fill="none" d="M-5-18l-5 7M6-18l4 6"/>
        <path fill="${coat}" d="M-7-7v-10q7-9 14 0v10Z"/>
        <circle cy="-28" r="10" fill="${hair}"/>
        <circle cy="-26" r="8.5" fill="#ffd0a2"/>
        <path fill="${hair}" d="M-9-25Q-12-39 1-37Q10-37 9-26L3-32Q1-28-9-25"/>
        <path stroke="#463647" stroke-linecap="round" stroke-width="2" d="M-3-26v1m6-1v1"/>
        ${i % 3 === 0 ? '<path d="M-9-29a9 9 0 0 1 18 0h3" fill="#f8bf24" stroke="#dd8d22" stroke-width="2"/>' : ''}
        <g class="sh-wait">
            <path d="M-10-52h20v11H3l-3 4-3-4h-7Z" fill="#b24318" stroke="white" stroke-linejoin="round" stroke-width="2"/>
            <path d="M-5-46h.1m5 0h.1m5 0h.1" stroke="white" stroke-linecap="round" stroke-width="2.5"/>
        </g>
    </g>`;
}

function car(i) {
    const paint = ['#15b995', '#31aee1', '#ffc442', '#fdfefe'][i % 4];
    return `<g>
        <ellipse cy="13" rx="36" ry="4" fill="#324569" opacity=".6"/>
        <path d="M-31 8V-6Q-31-10-26-10L-17-18H8Q13-18 23-7L32-5Q36-4 35 8Z" fill="${paint}" stroke="#293f5b" stroke-width="2"/>
        <path d="M-24-8l9-8h7v8Zm20 0v-8h11l11 8Z" fill="#245574"/>
        <path d="M3-15l-4 6m9-5L5-9" stroke="#92d9e6" stroke-width="2"/>
        <path d="M-30 1h63" stroke="white" opacity=".68" stroke-width="4"/>
        <path d="M-31-5h4v5h-4" fill="#ef5e42"/>
        <path d="M34-3h-5v5h6" fill="#fff5ae"/>
        <path d="M-19 9h.1M21 9h.1" stroke="#27344a" stroke-linecap="round" stroke-width="14"/>
        <path d="M-19 9h.1M21 9h.1" stroke="#d8e8f0" stroke-linecap="round" stroke-width="6"/>
    </g>`;
}

function streetMarkup() {
    return `<svg viewBox="0 0 480 296" aria-hidden="true" class="sc-street">
        ${skyline}
        <g id="sh-people">${repeat(24, rider)}</g>
        <g id="sh-cars">${repeat(24, car)}</g>
        <g id="sh-rain" stroke="#f3fcff" stroke-linecap="round" stroke-width="2.5">
            ${repeat(88, i => `<path d="M${(i * 71) % 528} ${(i * 53) % 325 - 68}l-4 10"/>`)}
        </g>
    </svg>`;
}

function createStreet(root) {
    const people = [...root.querySelector('#sh-people').children];
    const cars = [...root.querySelector('#sh-cars').children];
    const rain = root.querySelector('#sh-rain');
    const clouds = root.querySelector('#sh-clouds');
    const sun = root.querySelector('#sh-sun');
    const ferry = root.querySelector('#sh-ferry');
    const sky = root.querySelector('#sh-sky stop');
    let rows = [];
    function update({ wanted, offered, rides }, wet) {
        const gap = Math.min(34, 404 / Math.max(wanted, 1));
        const width = Math.min(89, 462 / Math.max(1, Math.ceil(offered / 2)));
        rain.style.opacity = wet ? '.68' : '0';
        sun.style.opacity = wet ? '0' : '1';
        sky.setAttribute('stop-color', wet ? '#8099b8' : '#79d9fb');
        people.forEach((node, i) => {
            node.style.display = i >= wanted ? 'none' : '';
            if (i >= wanted) return;
            const scale = Math.min(1, gap / 23) * (i % 3 ? 1 : .86);
            node.setAttribute('transform', `translate(${270 + (i - (wanted - 1) / 2) * gap} 195) scale(${scale})`);
            node.lastElementChild.style.display = i < rides ? 'none' : '';
        });
        rows = [];
        cars.forEach((node, i) => {
            node.style.display = i >= offered ? 'none' : '';
            if (i >= offered) return;
            node.style.opacity = i < rides ? '1' : '.53';
            const rowSize = Math.ceil((offered - i % 2) / 2);
            const x = 240 + ((rowSize - 1) / 2 - Math.floor(i / 2)) * width;
            rows.push({ node, x, y: i % 2 ? 272 : 230, scale: width / 86, moving: i < rides });
        });
    }
    function animate(time) {
        clouds.setAttribute('transform', `translate(${time * 1.6} 0)`);
        ferry.setAttribute('transform', `translate(${110 + time * 10} 0)`);
        rain.setAttribute('transform', `translate(${-time * 21 % 26} ${time * 50 % 62})`);
        for (const { node, x, y, scale, moving } of rows) {
            const dx = moving ? 7 - 20 * Math.exp(-time / 4) : 0;
            node.setAttribute('transform', `translate(${x + dx} ${y}) scale(${scale})`);
        }
    }
    return { update, animate };
}

const left = 56, right = 422, top = 34, bottom = 230;
const x = amount => left + (right - left) * amount / 24;
const y = price => bottom - (bottom - top) * (price - 12) / 16;

function lineMarkup(side, color) {
    return `<g data-line="${side}" color="${color}">
        <path class="sc-old" stroke="currentColor" stroke-width="2.5" stroke-dasharray="5 6" opacity=".45"/>
        <path class="sc-line" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
        <path class="sc-guide" stroke="currentColor" stroke-width="2" stroke-dasharray="4 4"/>
        <path class="sc-drag" data-drag="${side}" stroke="transparent" stroke-width="32"/>
        <g class="sc-grip" data-drag="${side}">
            <circle r="15" stroke="white" stroke-width="2" fill="currentColor"/>
            <path d="m-4-4-4 4 4 4m8-8 4 4-4 4" stroke="white" stroke-width="2.5" stroke-linejoin="round"/>
        </g>
        <g class="sc-dot" fill="currentColor" stroke="white" stroke-width="2">
            ${side === 'demand' ? '<circle r="7"/>' : '<rect x="-7" y="-7" width="14" height="14" rx="2"/>'}
        </g>
    </g>`;
}

function chartMarkup() {
    return `<svg viewBox="0 -9 448 291" class="sc-chart" role="img" aria-label="供给与需求曲线" text-anchor="middle">
        <g fill="#51667c" font-weight="700" font-size="15">
            <text x="10" y="9" text-anchor="start">车费（元）</text>
            <text x="438" y="277" text-anchor="end">每 10 分钟（单）</text>
            ${repeat(7, i => `<path stroke="#dfebf2" d="M${x(i*4)} ${top}V${bottom}"/><text class="sc-qty-tick" x="${x(i*4)}" y="252">${i*4}</text>`)}
            ${repeat(5, i => `<path stroke="#dfebf2" d="M${left} ${y(i*4+12)}H${right}"/><text class="sc-tick" x="35" y="${y(i*4+12)+5}">${i*4+12}</text>`)}
            <path d="M56 25v205h381m-388-196 7-9 7 9m364 189 10 7-10 7" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke="#7b95a9" stroke-width="2"/>
        </g>
        <g fill="none">
            <g id="sh-price">
                <path d="M56 0h366" stroke="#394965" stroke-width="1.8" stroke-dasharray="6 5"/>
                <path d="M56 0h366" stroke="transparent" stroke-width="24" data-drag="price"/>
                <g data-drag="price" class="sc-grip">
                    <rect y="-15" x="2" width="53" height="30" rx="9" fill="#29436a"/>
                    <path d="m10-4 4-4 4 4m-8 8 4 4 4-4" stroke="#fff" stroke-width="2"/>
                    <text x="35" y="6" fill="white" font-size="17" font-weight="800"></text>
                </g>
            </g>
            <path id="sh-gap" stroke="#f5bb31" stroke-width="10" opacity=".64"/>
            ${lineMarkup('demand', '#1564d4')}
            ${lineMarkup('supply', '#c45016')}
            <g id="sh-cross" stroke="#067f60" stroke-width="3">
                <circle r="11.5" fill="white"/><circle r="5" fill="#067f60"/>
            </g>
        </g>
        <g id="sh-amounts" font-size="16" font-weight="800">
            ${repeat(2, () => '<g><rect x="-13" y="-12" width="26" height="24" rx="6"/><text y="6" fill="white"></text></g>')}
        </g>
    </svg>`;
}

function createChart(root, model, onChange) {
    const svg = root.querySelector('.sc-chart');
    const at = (node, a, b) => node.setAttribute('transform', `translate(${a} ${b})`);
    let drag = null;
    let current;
    function plot(side, offset, response) {
        // At a prohibitive fare, quantity stays at zero along the vertical axis.
        const cutoff = (10 + offset) / response;
        const high = side === 'demand' ? Math.min(28, 20 + cutoff) : 28;
        const low = side === 'supply' ? Math.max(12, 20 - cutoff) : 12;
        const u = p => x(model.quantity(side, p, offset, response));
        return `M${u(high)} ${top}L${u(high)} ${y(high)}L${u(low)} ${y(low)}L${u(low)} ${bottom}`;
    }
    function updateLine(name, side, offset, response, value, price, balance, controls) {
        const group = svg.querySelector(`[data-line="${name}"]`);
        const canShift = controls.includes(name);
        const curve = plot(side, offset, response);
        group.querySelector('.sc-line').setAttribute('d', curve);
        group.querySelector('.sc-old').setAttribute('d', offset ? plot(side, 0, 1) : '');
        const target = group.querySelector('.sc-drag');
        target.setAttribute('d', canShift || controls.includes('price') ? curve : '');
        target.dataset.drag = canShift ? name : 'price';
        const grip = group.querySelector('.sc-grip');
        grip.style.display = canShift ? '' : 'none';
        if (canShift) {
            // An offset handle must not hide the reading or the intersection.
            const candidates = side === 'demand' ? [14, 17, 20, 23, 26] : [26, 23, 20, 17, 14];
            const anchor = candidates.find(p => Math.abs(p - price) >= 2 && Math.abs(p - balance) >= 2
                && model.quantity(side, p, offset) >= 1);
            at(grip, x(model.quantity(side, anchor, offset)), y(anchor));
        }
        at(group.querySelector('.sc-dot'), x(value), y(price));
        group.querySelector('.sc-guide').setAttribute('d', `M${x(value)} ${y(price)}V${bottom}`);
    }

    function update(state, result, compareSide, controls, animate) {
        svg.classList.toggle('sc-moving', animate);
        current = { ...state };
        const { price, demand, supply } = state;
        const first = compareSide ? result.flexible : result.wanted;
        const second = compareSide ? result.rigid : result.offered;
        updateLine('demand', compareSide || 'demand', demand, 1, first, price, result.balance, controls);
        updateLine('supply', compareSide || 'supply', supply, compareSide ? .25 : 1, second, price, result.balance, controls);
        const same = first === second;
        svg.querySelectorAll('.sc-qty-tick').forEach((node, i) => {
            node.style.opacity = Math.min(Math.abs(first - i*4), Math.abs(second - i*4)) < 2 ? '0' : '1';
        });
        [...svg.querySelector('#sh-amounts').children].forEach((node, i) => {
            node.style.display = i && same ? 'none' : '';
            node.setAttribute('fill', same ? (compareSide ? '#29436a' : '#067f60') : i ? '#b84a12' : '#1564d4');
            node.lastElementChild.textContent = i ? second : first;
            at(node, x(i ? second : first), 247);
        });
        svg.querySelectorAll('.sc-tick').forEach((node, i) => {
            node.style.opacity = Math.abs(i * 4 + 12 - price) < 2 ? '0' : '1';
        });
        const fare = svg.querySelector('#sh-price');
        at(fare, 0, y(price));
        fare.querySelector('text').textContent = price;
        fare.classList.toggle('sc-fixed', !controls.includes('price'));
        const cross = svg.querySelector('#sh-cross');
        cross.style.display = compareSide ? 'none' : '';
        if (!compareSide) at(cross, x(result.balancedRides), y(result.balance));
        svg.querySelector('#sh-gap').setAttribute('d', `M${x(first)} ${y(price)}H${x(second)}`);
        svg.setAttribute('aria-label', compareSide
            ? `车费${price}元，反应大的有${first}单，反应小的有${second}单。`
            : `车费${price}元，需求量${first}单，供给量${second}单，均衡点在${result.balance}元、${result.balancedRides}单。`);
    }

    const point = event => new DOMPoint(event.clientX, event.clientY).matrixTransform(svg.getScreenCTM().inverse());
    svg.addEventListener('pointerdown', event => {
        const key = event.target.closest('[data-drag]')?.dataset.drag;
        if (!key || drag || event.button !== 0) return;
        event.preventDefault();
        svg.setPointerCapture(event.pointerId);
        drag = { id: event.pointerId, start: point(event), key, value: current[key] };
        onChange(key, current[key]);
    });
    svg.addEventListener('pointermove', event => {
        if (drag?.id !== event.pointerId) return;
        const here = point(event);
        const delta = drag.key === 'price' ? (drag.start.y - here.y) * 16 / (bottom - top)
            : (here.x - drag.start.x) * 24 / (right - left);
        onChange(drag.key, drag.value + delta);
    });
    svg.addEventListener('lostpointercapture', () => { drag = null; });
    return update;
}

export function buildView(root, model, onChange) {
    root.querySelector('.sc-city').innerHTML = streetMarkup();
    root.querySelector('.sc-plot').innerHTML = chartMarkup();
    const street = createStreet(root);
    return { street, draw: createChart(root, model, onChange) };
}
