// Each cue gives its MP3 start time, fare, demand offset, supply offset and caption.
export const tracks = {
    bund: {
        src: '/static/subject-content/math/market-bund.4d7983c66547.mp3', duration: 41.28,
        cues: [
            [0, 20, 0, 0, "上海外滩，放学了！小满和爸爸想打车回家。"],
            [5.16, 20, 0, 0, "上海有了出租汽车新规。平台要查一查，司机和车的证件都齐了吗？"],
            [12.76, 20, 0, 0, "我们来做个小实验。只看这个路口的十分钟。"],
            [17.46, 20, 0, 0, "每单 20 元，10 单想打车，正好有 10 辆车能来。"],
            [22.84, 20, 0, -4, "假如有几辆车暂时不能接单，你看，橙色的供给线向左移了。"],
            [29.18, 20, 0, -4, "车费没变，还是 10 单想打车。现在只来了 6 辆，有几单要等呢？"],
            [36.04, 20, 0, -4, "10 减 6，等于 4。看，右边这 4 单还没配到车。"],
        ],
    },
    curves: {
        src: '/static/subject-content/math/market-curves.7610e670612d.mp3', duration: 45.16,
        cues: [
            [0, 20, 0, 0, "小满想省点零花钱。陈师傅要算一算，跑这一趟划算吗？"],
            [6.86, 20, 0, 0, "竖着看车费，横着看有几单。20 元时，两边都是 10 单。"],
            [13.09, 16, 0, 0, "车费降到 16 元，打车更合算了。蓝色圆点往右走，想打车的有 14 单。"],
            [20.45, 16, 0, 0, "陈师傅却想歇一歇了。橙色方点往左走，只能接 6 单。"],
            [26.23, 24, 0, 0, "再把车费提高到 24 元。小满改坐地铁，更多司机愿意过来了。"],
            [32.71, 24, 0, 0, "只有 6 单想打车，却能接 14 单。这回，有 8 辆车在等客！"],
            [39.22, 24, 0, 0, "你发现了吗？只改车费，点沿着线走。两条曲线都没搬家。"],
        ],
    },
    balance: {
        src: '/static/subject-content/math/market-balance.7144ffc4af33.mp3', duration: 39.1,
        cues: [
            [0, 20, 0, -4, "回到少了 4 辆车的路口。20 元时，10 单想打车，只能接 6 单。"],
            [6.91, 20, 0, -4, "想打车的单数更多，这叫短缺。要是车费可以变呢？"],
            [13.33, 24, 0, -4, "车费涨到 24 元，只有 6 单想打车，却能接 10 单。车多了，这叫过剩。"],
            [21.29, 22, 0, -4, "车费再降两元。看，22 元时，两个点碰到一起了！"],
            [26.74, 22, 0, -4, "想打车的有 8 单，能接的也有 8 单。这个交点，叫均衡点。"],
            [32.7, 22, 0, -4, "和原来的 20 元、10 单比，新的均衡价格高了，成交的单数少了。"],
        ],
    },
    rain: {
        src: '/static/subject-content/math/market-rain.d15f86ca8581.mp3', duration: 46.6,
        cues: [
            [0, 20, 0, 0, "晴天，20 元能配成 10 单。记住这个交点。"],
            [4.51, 20, 4, 0, "下雨啦！原来想走路的同学，现在也想打车了。"],
            [9.55, 20, 4, 0, "还是 20 元，想打车的从 10 单变成了 14 单。"],
            [14.46, 20, 4, 0, "每个价钱下，想打车的人都多了。需求增加，整条蓝线向右移。"],
            [21.27, 22, 4, 0, "车费涨到 22 元，刚好配成 12 单。新交点更高，也更靠右。"],
            [27.86, 22, 4, 4, "附近有证的车赶来了。每个价钱下都能多接几单，橙色的供给线向右移。"],
            [34.96, 20, 4, 4, "看新交点。车费又回到 20 元，这回却能配成 14 单！"],
            [40.7, 20, 4, 4, "换你来猜。如果附近新开了地铁站，哪条线会动呢？"],
        ],
    },
    riders: {
        src: '/static/subject-content/math/market-riders.30e99f01636e.mp3', duration: 44.39,
        cues: [
            [0, 20, 0, 0, "同样是打车，一家去逛街，一家赶火车。谁更容易改主意呢？"],
            [6.8, 20, 0, 0, "先看两组乘客。车费 20 元时，每组都是 10 单。"],
            [12.13, 24, 0, 0, "车费涨到 24 元。逛街可以改天去，也可以坐地铁。蓝线这组少了 4 单。"],
            [19.83, 24, 0, 0, "赶火车可等不得。看陡一些的橙线，这组只少了 1 单。"],
            [25.48, 28, 0, 0, "再涨到 28 元。逛街还剩 2 单，赶火车还有 8 单。"],
            [31.24, 28, 0, 0, "车费涨得一样多，单数变化的比例越大，需求弹性就越大。"],
            [37.59, 28, 0, 0, "赶火车的需求弹性小，更接近刚需。不过，也有人会换别的办法。"],
        ],
    },
    drivers: {
        src: '/static/subject-content/math/market-drivers.8bac542f1396.mp3', duration: 44.14,
        cues: [
            [0, 20, 0, 0, "换到司机这边。一个街区附近有空车，另一个街区的车几乎都在忙。"],
            [7.08, 20, 0, 0, "每单 20 元时，两个街区都能接 10 单。"],
            [11.41, 24, 0, 0, "车费涨到 24 元。附近有空车的街区，多接了 4 单。"],
            [17.36, 24, 0, 0, "另一个街区，司机想来，可是手头还有乘客。这里只多接了 1 单。"],
            [24.17, 28, 0, 0, "再涨到 28 元。蓝线这边能接 18 单，橙线这边只能接 12 单。"],
            [31.14, 28, 0, 0, "车费涨得一样多，能接的单数变化的比例越小，供给弹性就越小。"],
            [37.94, 28, 0, 0, "所以高峰时，就算车费涨了，也很难马上多出许多车。"],
        ],
    },
    dispatch: {
        src: '/static/subject-content/math/market-dispatch.cc970659083a.mp3', duration: 35.07,
        cues: [
            [0, 20, 0, 0, "最后，轮到你来调度啦。平常，20 元能配成 10 单。"],
            [5.63, 20, 4, 0, "突然下雨，多了 4 单想打车。先看蓝线往哪儿走。"],
            [10.81, 20, 4, -4, "偏偏这时，能来的车又少了 4 辆。橙线往左移了。"],
            [16.27, 20, 4, -4, "14 单想打车，只有 6 辆车。现在还差 8 辆。"],
            [21.38, 20, 4, -4, "小满的预算最多 22 元。光靠涨价，可解决不了这个问题。"],
            [27.98, 20, 4, -4, "你能调来附近的车，至少配成 12 单，让乘客和司机都不用等吗？"],
        ],
    },
};

const lessons = [
    {
        tab: '上海街头', title: '上海打车，谁在等谁？',
        story: '2026 年 12 月 20 日，上海出租汽车新规施行，网约车平台要核验司机和车辆的证件。假如外滩少了几辆能接单的车，小满一家还能马上出发吗？',
        controls: ['supply'],
        track: 'bund',
        idea: '把镜头对准同一个路口、同样远的路和同样的 10 分钟。一个小人代表一单，每辆车最多接一单。先假设车费不变，能来的车越少，越可能有人要等。',
        question: '10 单想打车，只有 6 辆车能来。最多能成几单？',
        options: ['4 单', '6 单', '10 单'], answer: 1,
        hint: '想一想，每一单都得配上几辆车？',
        why: '每辆车只能接一单。最多配成 6 对，剩下 4 单还在等。',
    },
    {
        tab: '读曲线', title: '车费变了，谁会改主意？',
        story: '小满可以和爸爸坐地铁。陈师傅要算电费和时间。两个人看到同一个车费，会作出一样的选择吗？',
        controls: ['price'],
        track: 'curves',
        idea: '在这个价钱下，乘客愿意又付得起的单数叫需求量，司机愿意又能接的单数叫供给量。把不同车费下的点连起来，就画出了需求曲线和供给曲线。只改车费，点会沿线走。',
        question: '天气、车源都没变，只把车费从 20 元调到 24 元，会怎样？',
        options: ['两条线都左移', '两边都想多接单', '需求量少，供给量多'], answer: 2,
        hint: '从 24 元向右看，蓝点和橙点各对着几单？',
        why: '有些乘客改坐地铁，更多司机愿意接单。价格变了，两个点沿着原来的线移动。',
    },
    {
        tab: '找均衡', title: '什么车费能让双方刚好配上？',
        story: '回到少了 4 辆车的路口。如果车费可以变，乘客和司机都会重新考虑。找找两条线在哪里相交。',
        controls: ['price'],
        track: 'balance',
        idea: '两边数量相等的交点叫均衡点。原来是 20 元、10 单，供给减少后变成 22 元、8 单。价格不动时可能要排队，价格能调时可能涨价。均衡只说数量相等，没说每个人都满意。',
        question: '原来 20 元能配成 10 单。供给减少后，新均衡在哪里？',
        options: ['22 元，8 单', '20 元，10 单', '24 元，6 单'], answer: 0,
        hint: '找绿色圆圈。向左读车费，向下读单数，两个数量要一样。',
        why: '20 元时还缺 4 单。22 元时两边都是 8 单，单价更高，配成的单数更少。',
    },
    {
        tab: '移曲线', title: '下雨了，哪条线先动？',
        story: '先假设雨只改变乘客的选择。即使车费不变，原本想走路的同学也想打车了。附近的司机后来也赶来了。',
        controls: ['price', 'demand', 'supply'], events: true,
        track: 'rain',
        idea: '先选同一个价钱比一比。地铁开通，打车的人减少，需求线往左。合规车辆增加，供给线往右。要是道路积水让司机接单变慢，供给线还可能往左。虚线记下原来的位置。',
        question: '新地铁站开通，每种车费下都少了几单想打车。哪条线会动？',
        options: ['供给线向右', '需求线向左', '只有点沿线走'], answer: 1,
        hint: '先看发生改变的是乘客的选择，还是司机能接的单数。',
        why: '地铁给乘客多了一种选择。同一个价钱下，想打车的单数少了，整条需求线向左移。',
    },
    {
        tab: '看弹性', title: '同样涨 4 元，谁更容易改主意？',
        story: '两组家庭各有 10 单。有人想去逛街，可以坐地铁。有人正赶火车，换车就可能迟到。',
        controls: ['price'], compare: true,
        track: 'riders',
        question: '20 元涨到 24 元，逛街从 10 单减到 6 单，赶火车从 10 单减到 9 单。谁的需求弹性更小？',
        options: ['赶火车的家庭', '逛街的家庭', '两组一样大'], answer: 0,
        hint: '弹性小，指的是同样涨价，数量变化的比例更小。',
        why: '赶车少了十分之一，逛街少了十分之四。赶车更接近刚需，仍有人会换别的办法。',
    },
    {
        tab: '调度挑战', title: '雨天出发，能让大家都坐上车吗？',
        story: '下雨多了 4 单需求，能接的车却少了 4 辆。小满请你调来附近的合规车辆，想办法让乘客和司机都不用等。',
        controls: ['price', 'supply'], challenge: true,
        track: 'dispatch',
        idea: '同样是车费上涨，可能是想打车的人多了，也可能是能接的车少了。两件事一起发生，成交量要看哪条线移动得更多。平日够用的车，高峰时可能就不够了。',
    },
];

const sides = {
    demand: {
        labels: ['逛街', '赶火车'],
        idea: '同样涨价，单数变化的比例越大，需求弹性越大。赶火车缺少替代办法，需求弹性小，更接近我们常说的“刚需”。再急也可能有人改乘地铁。只有数量完全不变，才会是一条竖线。',
    },
    supply: {
        labels: ['附近有空车', '附近车很少'],
        story: '两个街区原来都能接 10 单。一边有合规空车随时能来，另一边的车几乎都在路上了。',
        quiz: {
            question: '20 元涨到 24 元，两个街区分别多接了 4 单和 1 单。哪个街区的供给弹性更大？',
            options: ['附近车很少的街区', '附近有空车的街区', '两个街区一样大'], answer: 1,
            hint: '两个街区原来都能接 10 单。车费涨得一样多，谁能多接更多单？',
            why: '附近有空车的街区可以多接 4 单，变化比例更大，供给弹性也更大。',
        },
        idea: '车费涨得一样多，附近有空车就容易多接单，供给弹性大。高峰期车都在忙，就算价格涨了，短时间也很难多接几单，供给弹性小。过一阵子，更多车可能赶来。',
    },
};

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

const paths = {
    play: 'M6 3l15 9-15 9Z',
    pause: 'M6 4h4v16H6zM14 4h4v16h-4z',
    back: 'm12 19-7-7 7-7M19 12H5',
    next: 'm12 5 7 7-7 7M5 12h14',
    reset: 'M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8M3 3v5h5',
    check: 'm20 6-11 11-5-5',
    up: 'M12 5v14M5 12h14',
    down: 'M5 12h14',
    pin: 'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
    bulb: 'M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5M9 18h6M10 22h4',
    volume: 'M11 4 5 9H2v6h3l6 5V4ZM15.54 8.46a5 5 0 0 1 0 7.07M19.07 4.93a10 10 0 0 1 0 14.14',
    muted: 'M11 4 5 9H2v6h3l6 5V4ZM22 9l-6 6M16 9l6 6',
};
function icon(name) {
    return `<svg class="sc-icon" aria-hidden="true" viewBox="0 0 24 24" fill="${['play','pause'].includes(name) ? 'currentColor' : 'none'}"
        stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round"><path d="${paths[name]}"/></svg>`;
}

const inputs = { price: '每单车费', demand: '想打车的单数变化', supply: '能接的单数变化' };
function slider(name, [min, max, step]) {
    const label = inputs[name];
    return `<div class="sc-input" data-field="${name}">
        <label for="sc-${name}">${label} <output id="sc-${name}-value" for="sc-${name}"></output></label>
        <div class="sc-range">
            <button type="button" aria-label="减少${label}" title="减少${label}" data-inc="-1">${icon('down')}</button>
            <input id="sc-${name}" type="range" min="${min}" max="${max}" step="${step}">
            <button type="button" aria-label="增加${label}" title="增加${label}" data-inc="1">${icon('up')}</button>
        </div>
    </div>`;
}

function markup(limits) {
    return `
    <header class="sc-header">
        <div><span>科普启蒙</span>第 1 章 · 经济学启蒙</div>
        <strong id="sc-progress" title="本机学习进度"></strong>
    </header>
    <div class="sc-heading">
        <h2 id="sc-title" tabindex="-1">上海打车，谁在等谁？</h2>
        <span class="sc-subject">供给与需求</span>
    </div>
    <nav class="sc-nav" aria-label="本章小节">
        ${lessons.map((lesson, i) => `<button type="button" data-scene="${i}"><span>${i+1}</span>${lesson.tab}</button>`).join('')}
    </nav>
    <p class="sc-story" id="sc-story"></p>
    <div class="sc-experiment">
        <div class="sc-stage">
            <section class="sc-scene" aria-label="上海网约车模拟">
                <div class="sc-stage-label">${icon('pin')}上海 · 外滩 <span>课堂模拟，非实测数据</span></div>
                <div class="sc-city"></div>
                <div class="sc-metrics">
                    <div><span>想打车</span><strong id="sc-want"></strong> 单</div>
                    <div><span>能接单</span><strong id="sc-offer"></strong> 单</div>
                    <div><span>配成</span><strong id="sc-rides"></strong> 单</div>
                </div>
                <p id="sc-status"></p>
                <div id="sc-groups" hidden>
                    <div class="sc-switch" role="group" aria-label="比较弹性">
                        <button type="button" data-side="demand">需求弹性</button>
                        <button type="button" data-side="supply">供给弹性</button>
                    </div>
                    <h3 id="sc-percent"></h3>
                    ${[0,1].map(i => `<div class="sc-group">
                        <div><b id="sc-group-${i}"></b><span id="sc-count-${i}"></span></div>
                        <div class="sc-units" aria-hidden="true">${'<i></i>'.repeat(18)}</div>
                    </div>`).join('')}
                    <p id="sc-elastic-note"></p>
                </div>
            </section>
            <section class="sc-graph" aria-label="曲线实验">
                <div class="sc-legend"><span id="sc-first"></span><span id="sc-second"></span></div>
                <div class="sc-plot"></div>
                <div class="sc-balance"><span id="sc-eq"></span><span id="sc-before">虚线为原曲线</span></div>
            </section>
        </div>
        <div class="sc-player">
            <button type="button" id="sc-play"></button>
            <input type="range" id="sc-time" aria-label="动画进度" min="0" step="0.01" value="0">
            <span id="sc-clock"></span>
            <button type="button" id="sc-voice" aria-label="语音讲解" aria-pressed="true" title="关闭语音讲解">${icon('volume')}</button>
            <button type="button" id="sc-reset" aria-label="重置本节实验" title="重置本节实验">${icon('reset')}</button>
        </div>
        <p id="sc-audio-state" role="status" hidden></p>
        <p class="sc-caption" id="sc-caption" role="status"></p>
        <div id="sc-events" role="group" aria-label="同一车费下的变化" hidden>
            <button type="button" data-shift="demand" data-units="-4">地铁开通</button>
            <button type="button" data-shift="demand" data-units="4">下起大雨</button>
            <button type="button" data-shift="supply" data-units="-4">可用车减少</button>
            <button type="button" data-shift="supply" data-units="4">附近车赶来</button>
        </div>
        <div class="sc-controls">${Object.entries(limits).map(([name, range]) => slider(name, range)).join('')}</div>
    </div>
    <div class="sc-takeaway">${icon('bulb')}<p id="sc-idea"></p></div>
    <details class="sc-extra" id="sc-elastic-math" hidden>
        <summary>两条线谁更陡？弹性怎么算？</summary>
        <p>这里用同一把尺子、同一个起点来比。线越陡，车费变动同样多时，单数变动越少。换了起点或坐标刻度，光看陡不陡就不够了。</p>
        <p>我们从原来的 20 元、10 单算起。车费涨到 24 元，涨了五分之一，也就是 20%。一组变了 4 单，也就是 40%。另一组变了 1 单，也就是 10%。</p>
        <p>用单数变化的百分比除以车费变化的百分比，只比大小。第一组是 40% ÷ 20% = 2，弹性大。第二组是 10% ÷ 20% = 0.5，弹性小。</p>
    </details>
    <section class="sc-quiz" aria-labelledby="sc-question">
        <h3 id="sc-question"></h3>
        <div class="sc-answers"></div>
        <p id="sc-feedback" role="status" hidden></p>
    </section>
    <div id="sc-award" hidden><strong>本章完成！</strong> 你已经能用供给和需求解释一次打车了。下次食堂的包子提前卖完，想想是买的人多了，还是出笼的包子少了？</div>
    <footer class="sc-footer">
        <button id="sc-prev" type="button">${icon('back')}上一节</button>
        <button id="sc-next" type="button"></button>
    </footer>
    <details class="sc-sources">
        <summary>真实的上海发生了什么？</summary>
        <p><b>新规</b>　上海新修订的《上海市出租汽车条例》自 2026 年 12 月 20 日起施行。司机要有从业资格证，车要有运输证，平台要核验相关许可。这样做有助于规范服务、保障出行安全。网约车有自己的定价规则。</p>
        <p><b>观察与猜想</b>　微信评论文章提到一些乘客感到车更难叫。如果短时间内能接单的车减少，模型里可能要多等，或者车费变高。这和全市的实际变化有多大关系，还要看数据。</p>
        <p><b>怎么查证</b>　可以比较新规前后同一地点、同一时段、相同天气和路程的叫车数、在线车辆、等车时间和车费。遇上大雨、堵车或放学高峰，供给和需求都可能变。</p>
        <p><b>模型的边界</b>　这里假设每单路程一样，每辆车只接一单，平台抽成比例不变，能配对就成交。数字是为练习设计的，不能用缺少几辆车直接推算要等几分钟，也不能从车费推算司机扣除租车费、电费后的收入。</p>
        <a href="https://www.shrd.gov.cn/shrd/gk/content/0000e61c-4a00-478f-9b64-0f19e4b23247.html" target="_blank" rel="noopener noreferrer">上海人大《上海市出租汽车条例》第十一、二十三、二十五条</a>
        <a href="https://mp.weixin.qq.com/s/UOuWCug3-KTMK9R-S9gZFg" target="_blank" rel="noopener noreferrer">情境来源 · 张是之《各位，这可是上海啊》</a>
    </details>`;
}

const signed = number => number > 0 ? '+' + number : String(number);
const clock = seconds => Math.floor(seconds / 60) + ':' + String(Math.floor(seconds % 60)).padStart(2, '0');
function fillRange(input, value) {
    input.value = value;
    const percent = (input.valueAsNumber - Number(input.min)) * 100 / (Number(input.max) - Number(input.min));
    input.style.setProperty('--fill', percent + '%');
}

// Play a single MP3 per scene. Keep one media element so Safari can reuse
// the user's playback permission when they switch between the two groups.
export function createNarrator(update, finish, notice) {
    const player = typeof window.Audio === 'function' ? new window.Audio() : null;
    let frame, timeout, source, session = 0;
    let position = 0;
    function stop() {
        session++;
        clearTimeout(timeout);
        cancelAnimationFrame(frame);
        if (!player) return;
        player.onloadedmetadata = player.onended = player.onerror = null;
        player.onwaiting = player.onplaying = player.onpause = null;
        player.pause();
    }
    function start(track, from, voice) {
        stop();
        const id = session;
        position = from;
        notice('');
        function advance(next) {
            position = Math.min(track.duration, next);
            update(position);
            if (position < track.duration) return true;
            stop();
            finish();
            return false;
        }
        function silent(message) {
            if (id !== session) return;
            stop();
            const run = session;
            notice(message);
            const origin = performance.now() - position * 1000;
            function tick(now) {
                if (run === session && advance((now - origin) / 1000)) frame = requestAnimationFrame(tick);
            }
            frame = requestAnimationFrame(tick);
        }
        if (!voice) return silent('');
        const failed = () => silent('讲解音频暂时不可用，动画和字幕继续播放。');
        if (!player) return failed();
        const waiting = () => {
            if (id !== session) return;
            clearTimeout(timeout);
            timeout = setTimeout(failed, 7000);
        };
        function tick() {
            if (id !== session) return;
            if (advance(player.currentTime)) frame = requestAnimationFrame(tick);
        }
        try {
            if (source !== track.src || player.error) {
                source = track.src;
                player.src = source;
            }
            // Some WebKit versions can't seek until the media metadata arrives.
            const align = () => {
                if (id !== session) return;
                if (Math.abs(player.currentTime - from) > .01) player.currentTime = from;
            };
            if (player.readyState) align();
            else player.onloadedmetadata = align;
            player.onerror = failed;
            player.onwaiting = waiting;
            player.onplaying = () => {
                if (id !== session) return;
                clearTimeout(timeout);
                cancelAnimationFrame(frame);
                frame = requestAnimationFrame(tick);
            };
            player.onended = () => { if (id === session) advance(track.duration); };
            player.onpause = () => {
                if (id === session && player.paused && !player.ended) {
                    stop();
                    finish();
                }
            };
            waiting();
            // Call play directly during the click, without awaiting a fetch.
            player.play().catch(failed);
        } catch (_) {
            failed();
        }
    }
    return { start, stop };
}

export function createLesson(root, model, view) {
    root.innerHTML = markup(model.limits);
    const find = selector => root.querySelector(selector);
    const all = selector => root.querySelectorAll(selector);
    const byId = name => document.getElementById('sc-' + name);
    const stage = view.buildView(root, model, change);
    const timeline = byId('time');
    const play = byId('play');
    const fields = Object.keys(model.limits);
    const ranges = Object.fromEntries(fields.map(name => {
        const input = byId(name);
        const [decrease, increase] = input.parentElement.querySelectorAll('button');
        return [name, { input, decrease, increase }];
    }));
    const prefersStill = window.matchMedia('(prefers-reduced-motion: reduce)');
    let key, index, lesson, track, frames, values, seconds, duration, compareSide, playing, manual;
    let voice = true;
    let done = new Set();
    const narrator = createNarrator(seek, pause, message => {
        text('audio-state', message);
        byId('audio-state').hidden = !message;
    });

    function progress() {
        byId('progress').textContent = `已解答 ${done.size} / ${lessons.length}`;
        all('[data-scene]').forEach((button, i) => {
            button.setAttribute('aria-current', i === index ? 'step' : 'false');
            button.setAttribute('aria-label', `第${i+1}节 ${lessons[i].tab}${done.has(i) ? '，已完成' : ''}`);
            button.querySelector('span').innerHTML = done.has(i) ? icon('check') : String(i+1);
        });
        byId('award').hidden = done.size !== lessons.length;
        const next = lessons[index + 1];
        const name = next ? '下一节 · ' + next.tab : done.size === lessons.length ? '回到开头' : '去未完成的小节';
        byId('next').innerHTML = name + icon('next');
    }

    function save() {
        try {
            localStorage.setItem(key, JSON.stringify({ index, done: [...done], voice }));
        } catch (_) { /* Progress remains in memory when storage is unavailable. */ }
    }

    function text(id, value) {
        const node = byId(id);
        if (node.textContent !== value) node.textContent = value;
    }

    function compareGroups(result) {
        const { labels } = sides[compareSide];
        const { flexible, rigid, flexiblePercent, rigidPercent, pricePercent } = result;
        text('percent', `20 元 → ${values.price} 元（${signed(pricePercent)}%）`);
        all('.sc-units').forEach((row, i) => {
            const count = i ? rigid : flexible;
            text('group-' + i, labels[i]);
            text('count-' + i, `10 → ${count} 单（${signed(i ? rigidPercent : flexiblePercent)}%）`);
            [...row.children].forEach((unit, j) => {
                unit.classList.toggle('sc-full', j < count);
                unit.classList.toggle('sc-lost', j >= count && j < 10);
            });
        });
        text('elastic-note', pricePercent
            ? `${labels[0]}的单数变动比例是车费变动比例的 2 倍，${labels[1]}的只有一半。`
            : '起点相同，每组都是 10 单。');
        text('eq', '两组都从 20 元、10 单出发');
        return pricePercent
            ? `相同的车费变化，${labels[0]}变了 ${Math.abs(flexible - 10)} 单，${labels[1]}只变了 ${Math.abs(rigid - 10)} 单。`
            : '车费从 20 元涨到 24 元，哪一组的单数变化会更大？';
    }

    function street(result) {
        const { wanted, offered, rides, waiting, idle, balance, balancedRides } = result;
        stage.street.update(result, values.demand > 0);
        text('want', String(wanted));
        text('offer', String(offered));
        text('rides', String(rides));
        text('status', waiting ? `还差 ${waiting} 辆车 · 有人等车`
            : idle ? `空着 ${idle} 辆车 · 有车等客` : '刚好配上 · 没人排队');
        byId('status').classList.toggle('sc-short', !!waiting || !!idle);
        text('eq', `均衡点　${balance} 元 · ${balancedRides} 单`);
        if (waiting) return `${values.price} 元时，${wanted} 单想打车，能接 ${offered} 单。相差 ${wanted} − ${offered} = ${waiting} 单，出现短缺。`;
        if (idle) return `${values.price} 元时，可以接 ${offered} 单，只有 ${wanted} 单想打车。多出 ${offered} − ${wanted} = ${idle} 个接单机会，出现过剩。`;
        return `在 ${balance} 元这个交点，供给量和需求量都是 ${rides} 单。双方刚好配上了！`;
    }

    function render() {
        const result = compareSide ? model.compare(compareSide, values.price) : model.market(values);
        stage.draw(values, result, compareSide, lesson.controls, playing);
        const explanation = compareSide ? compareGroups(result) : street(result);
        text('caption', manual ? explanation : currentCaption());
        byId('before').hidden = !(values.demand || values.supply);
        if (lesson.events) {
            all('[data-shift]').forEach(button => {
                const selected = values[button.dataset.shift] === Number(button.dataset.units);
                button.setAttribute('aria-pressed', String(selected));
            });
        }
        for (const name of lesson.controls) {
            const value = values[name];
            const { input, decrease, increase } = ranges[name];
            fillRange(input, value);
            const label = name === 'price' ? value + ' 元' : value ? signed(value) + ' 单' : '不变';
            text(name + '-value', label);
            input.setAttribute('aria-valuetext', label);
            decrease.disabled = value <= Number(input.min);
            increase.disabled = value >= Number(input.max);
        }
        if (lesson.challenge) byId('feedback').hidden = true;
    }

    function playButton() {
        const label = playing ? '暂停' : manual || seconds === duration ? '重播' : seconds ? '继续' : '播放';
        play.innerHTML = icon(playing ? 'pause' : 'play') + label;
        play.title = label + '本节动画';
    }

    function voiceButton() {
        const button = byId('voice');
        button.innerHTML = icon(voice ? 'volume' : 'muted');
        button.title = voice ? '关闭语音讲解' : '开启语音讲解';
        button.setAttribute('aria-pressed', String(voice));
    }

    function pause() {
        narrator.stop();
        playing = false;
        byId('audio-state').hidden = true;
        if (lesson) playButton();
    }

    function currentCaption() {
        let i = track.cues.length - 1;
        while (i && track.cues[i][0] > seconds) i--;
        return track.cues[i][4];
    }

    function seek(time, force = false) {
        seconds = Math.max(0, Math.min(time, duration));
        fillRange(timeline, seconds);
        text('clock', `${clock(seconds)} / ${clock(duration)}`);
        timeline.setAttribute('aria-valuetext', `第 ${Math.floor(seconds)} 秒，共 ${duration} 秒`);
        const next = model.frameAt(frames, seconds, compareSide);
        const changed = force || manual || fields.some(name => values[name] !== next[name]);
        manual = false;
        values = next;
        if (changed) render();
        else text('caption', currentCaption());
        if (!compareSide) stage.street.animate(prefersStill.matches ? 0 : seconds);
        if (!playing) playButton();
    }

    function togglePlay() {
        if (playing) return pause();
        if (manual || seconds === duration) seek(0);
        playing = true;
        playButton();
        narrator.start(track, seconds, voice);
    }

    function change(name, target) {
        if (!lesson.controls.includes(name)) return;
        if (playing) pause();
        // Every challenge attempt starts from the same rainy situation.
        if (lesson.challenge && seconds < duration) seek(duration);
        const value = model.adjust(name, target, compareSide);
        if (manual && values[name] === value) return;
        const firstEdit = !manual;
        manual = true;
        values[name] = value;
        render();
        if (!compareSide) stage.street.animate(prefersStill.matches ? 0 : seconds);
        if (firstEdit) playButton();
    }

    function feedback(ok, message) {
        const node = byId('feedback');
        node.hidden = false;
        node.classList.toggle('sc-correct', ok);
        node.textContent = message;
        if (ok) {
            done.add(index);
            save();
            progress();
        }
    }

    function checkPlan() {
        pause();
        if (seconds < duration) seek(duration);
        const { rides, idle, waiting } = model.market(values);
        if (values.price > 22) return feedback(false, '车费超出 22 元了。附近还能调来更多车吗？');
        if (waiting) return feedback(false, `还有 ${waiting} 单在等。增加能接单的车，或在预算内调整车费试试。`);
        if (idle) return feedback(false, `还有 ${idle} 辆空车。能少调几辆车，或者把车费调低一点吗？`);
        if (rides < 12) return feedback(false, '还没配成 12 单。能再调来一些车吗？');
        feedback(true, `调度成功！比雨天开始时多了 ${values.supply + 4} 辆车，在 ${values.price} 元时刚好配成 ${rides} 单。试试另一种车费也能配平吗？`);
    }

    function question() {
        const quiz = sides[compareSide]?.quiz || lesson;
        const answers = find('.sc-answers');
        answers.replaceChildren();
        byId('feedback').hidden = true;
        text('question', lesson.challenge ? '车费最多 22 元，至少配成 12 单，没人等车也没车等客。' : quiz.question);
        if (lesson.challenge) {
            const check = document.createElement('button');
            check.type = 'button';
            check.textContent = '检查我的方案';
            check.addEventListener('click', checkPlan);
            answers.append(check);
            return;
        }
        quiz.options.forEach((label, i) => {
            const button = document.createElement('button');
            button.type = 'button';
            button.textContent = label;
            button.addEventListener('click', () => {
                const correct = quiz.answer === i;
                for (const option of answers.children) option.removeAttribute('data-result');
                button.dataset.result = correct ? 'correct' : 'retry';
                feedback(correct, correct ? '答对了！' + quiz.why : quiz.hint);
            });
            answers.append(button);
        });
    }

    function chooseSide(side) {
        compareSide = side;
        track = tracks[side === 'supply' ? 'drivers' : lesson.track];
        frames = model.narrationFrames(track.cues);
        duration = track.duration;
        timeline.max = duration;
        const groups = sides[side];
        const labels = groups?.labels || ['需求曲线', '供给曲线'];
        text('first', labels[0]);
        text('second', labels[1]);
        text('idea', groups?.idea || lesson.idea);
        text('story', groups?.story || lesson.story);
        byId('groups').hidden = !side;
        byId('elastic-math').hidden = !side;
        find('.sc-scene').classList.toggle('sc-comparing', !!side);
        all('[data-side]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.side === side)));
    }

    function select(i, focus = true) {
        pause();
        index = i;
        lesson = lessons[i];
        chooseSide(lesson.compare ? 'demand' : null);
        text('title', lesson.title);
        byId('prev').disabled = !i;
        byId('events').hidden = !lesson.events;
        byId('price').step = lesson.compare ? 4 : 1;
        all('[data-field]').forEach(node => { node.hidden = !lesson.controls.includes(node.dataset.field); });
        question();
        progress();
        seek(lesson.challenge ? duration : 0, true);
        save();
        if (focus) {
            byId('title').focus({ preventScroll: true });
            root.scrollIntoView({ block: 'start' });
        }
    }

    function reset() {
        pause();
        key = null;
        done.clear();
        find('.sc-sources').open = false;
        byId('elastic-math').open = false;
        byId('feedback').hidden = true;
        byId('award').hidden = true;
    }

    function open(username) {
        const storageKey = 'earthturtle:math:market:v1:' + username;
        if (key === storageKey) return;
        reset();
        key = storageKey;
        let start = 0;
        voice = true;
        const valid = n => Number.isInteger(n) && n >= 0 && n < lessons.length;
        try {
            const stored = JSON.parse(localStorage.getItem(key));
            if (valid(stored?.index)) start = stored.index;
            voice = stored?.voice !== false;
            if (Array.isArray(stored?.done)) done = new Set(stored.done.filter(valid));
        } catch (_) { /* A new lesson still works without saved progress. */ }
        voiceButton();
        select(start, false);
    }

    all('[data-scene]').forEach((button, i) => button.addEventListener('click', () => select(i)));
    all('[data-shift]').forEach(button => button.addEventListener('click', () => {
        const { shift, units } = button.dataset;
        change(shift, values[shift] === Number(units) ? 0 : Number(units));
    }));
    all('[data-side]').forEach(button => button.addEventListener('click', () => {
        if (compareSide === button.dataset.side) return;
        const resume = playing;
        pause();
        chooseSide(button.dataset.side);
        question();
        if (manual) render();
        else seek(0, true);
        if (resume) togglePlay();
    }));
    for (const name of fields) {
        const { input, decrease, increase } = ranges[name];
        input.addEventListener('input', () => change(name, input.valueAsNumber));
        [decrease, increase].forEach(button => {
            button.addEventListener('click', () => change(name, values[name] + Number(button.dataset.inc) * Number(input.step)));
        });
    }
    play.addEventListener('click', togglePlay);
    byId('voice').addEventListener('click', () => {
        voice = !voice;
        voiceButton();
        if (playing) narrator.start(track, seconds, voice);
        save();
    });
    timeline.addEventListener('pointerdown', pause);
    timeline.addEventListener('input', () => {
        pause();
        seek(timeline.valueAsNumber);
    });
    byId('reset').addEventListener('click', () => {
        pause();
        seek(lesson.challenge ? duration : 0, true);
    });
    byId('prev').addEventListener('click', () => select(index - 1));
    byId('next').addEventListener('click', () => {
        const next = index + 1 < lessons.length ? index + 1 : lessons.findIndex((_, i) => !done.has(i));
        select(Math.max(0, next));
    });
    document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });

    return { open, pause, reset };
}
