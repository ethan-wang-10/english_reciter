(() => {
    'use strict';

    const common = ['split', 'sail', 'pack', 'round', 'teams'];
    const routes = new Map([
        ['math-grade4-term1-midterm-points', { name: '期中', stops: [...common, 'harbor'] }],
        ['math-grade4-term1-final-points', { name: '期末', stops: [...common, 'water', 'flags', 'angle', 'market', 'beacon'] }],
    ]);

    // Each stop has a stable key across routes. Its art index is a cell in journey-islands.svg.
    const stops = {
        split:  { art: 0, unit: 1, name: '灯泡工坊', topic: '乘法分配律' },
        sail:   { art: 1, unit: 2, name: '航线湾', topic: '方向与位置' },
        pack:   { art: 2, unit: 3, name: '渡船码头', topic: '有余数的除法' },
        round:  { art: 3, unit: 4, name: '潮汐观测站', topic: '大数与近似数' },
        teams:  { art: 4, unit: '拓展', name: '接力桥', topic: '差量与临界点' },
        harbor: { art: 5, unit: '综合', name: '港口信号塔', topic: '期中大挑战' },
        water:  { art: 6, unit: 5, name: '淡水泉', topic: '计量单位' },
        flags:  { art: 7, unit: 6, name: '彩帆岛', topic: '平均分与分数' },
        angle:  { art: 8, unit: 7, name: '探照灯台', topic: '线与角' },
        market: { art: 9, unit: 8, name: '贝壳集市', topic: '假设与替换' },
        beacon: { art: 10, unit: 9, name: '远海灯塔', topic: '全册大挑战' },
    };

    const field = (name, answer, unit, miss) => ({ name, answer, unit, miss });
    const solve = (title, task, fields, hint, why) => ({ kind: 'solve', title, task, fields, hint, why });
    function choose(title, task, choices, hint, why, offset) {
        // Wrong choices carry their own explanation. Rotate positions on replay.
        const options = choices.map(([label, miss]) => ({ label, miss }));
        const pivot = offset % options.length;
        return { kind: 'choose', title, task, options: [...options.slice(pivot), ...options.slice(0, pivot)], hint, why };
    }

    function split(v) {
        const rows = 4 + v, cols = 13 + v, rest = cols - 10;
        const bags = 24 + v * 12;
        return [
            {
                kind: 'split', rows, cols, goal: 10, title: '一刀分出整盒灯泡',
                task: `工坊有 ${rows} 排灯泡，每排 ${cols} 只。沿着列分成两堆，让左边每排刚好能装一盒，每盒 10 只。`,
                hint: '先看第一排。左边够一盒时，其他几排是不是也正好够？',
                check: n => n < 10 ? `左边每排还差 ${10 - n} 只才满一盒。` : `每排多了 ${n - 10} 只，散装的都要留在右边。`,
                why: `分界线只改变分组，灯泡没有增减。左边 ${rows}×10，右边还有 ${rows} 排，每排 ${rest} 只。两边合起来是 ${rows * 10}＋${rows * rest}＝${rows * cols} 只。`,
            },
            choose('右边的乘数去哪儿了？', `小伙伴把灯泡总数写成 ${rows}×10＋${rest}。这道算式漏掉了什么？`,
                [[`右边还有 ${rows - 1} 排散装灯泡`], ['左边只算了一排', `左边的 ${rows}×10 已经算了全部整盒。对照一下右边。`],
                    ['没漏，分开以后直接加就行', `想象只拿走右边第一排的 ${rest} 只，下面还有吗？`]],
                '把每排的散装灯泡圈成一小组，一共有几组？',
                `每一排都分成 10 和 ${rest}。所以 ${rows}×(10＋${rest})＝${rows}×10＋${rows}×${rest}。这就是乘法分配律，两部分都要乘排数。`, v + 1),
            solve('换成票，能倒着合吗？', `码头上午卖了 99 本船票，下午又卖了 1 本。每本 ${bags} 张。一天共卖了多少张？`,
                [field('一共', bags * 100, '张', '下午又卖了一整本，增加了几张？把两次卖出的本数先合起来。')],
                `给单独的一本也写上乘法。${bags}×99＋${bags}×1 有哪个相同的因数？`,
                `每本张数相同，先合并本数。${bags}×99＋${bags}＝${bags}×(99＋1)＝${bags * 100}。拆开能算，反过来凑整也能算。`),
        ];
    }

    const directions = ['北', '东北', '东', '东南', '南', '西南', '西', '西北'];
    function sail(v) {
        const first = [1, 7, 3][v], second = [2, 6, 0][v];
        const reverse = (first + 4) % 8;
        const face = [4, 2, 6][v];
        return [
            {
                kind: 'sail', start: [[0, 2], [2, 2], [0, 1]][v], course: [first, second],
                title: '绕过暗礁，取到信号旗',
                task: '从码头出发，先到旗子，再到灯塔。每次走到相邻的一格，只用两步。',
                hint: '图上北下南，左西右东。斜走一格能同时改变上下、左右两个方向。',
                why: `第一段向${directions[first]}，第二段从旗子重新出发，向${directions[second]}。走完一段，下一段的观察点就变了。`,
            },
            choose('站在旗边回头看', `旗子在码头的${directions[first]}方。现在站在旗边，码头在哪儿？`,
                [[directions[reverse] + '方'], [directions[first] + '方', '这是从码头看旗子的方向。把箭头反过来试试。'],
                    [directions[(reverse + 2) % 8] + '方', '回程时，上下和左右都要反过来。你只换了一个方向。']],
                '沿刚才的第一段原路返回，想想哪两个方向都变了。',
                `两个地点没动，观察点互换，方向就相反。去程向${directions[first]}，原路返回向${directions[reverse]}。`, v + 2),
            choose('甲板上的左手', `船长现在面向${directions[face]}。他向左转了一个直角，现在面向哪边？`,
                [[directions[(face + 6) % 8]], [directions[(face + 2) % 8], '这是右转的结果。先让自己和船长朝向相同。'],
                    [directions[(face + 4) % 8], '这是转身回头的方向，左转一个直角只转四分之一圈。']],
                '在纸上标出上北下南、左西右东。手指朝船头方向，逆时针转四分之一圈。',
                `站在船长的位置，左转就是逆时针转 90°。从${directions[face]}转到${directions[(face + 6) % 8]}。地图上的西一直在左边，人的左边却会随朝向变化。`, v),
        ];
    }

    function pack(v) {
        const seats = 6 + v, people = 4 * seats + 2 + v;
        const size = 7 + v, total = size * (5 + v) + 3;
        return [
            {
                kind: 'pack', seats, people, goal: Math.ceil(people / seats),
                title: '一位船员也不能落下',
                task: `${people} 名船员同时过海，每条船最多坐 ${seats} 人。调来尽量少的船，让大家一次出发。`,
                hint: '只要岸上还有人，就需要一个座位。再看能否撤走一条船。',
                check: n => n * seats < people ? `还有 ${people - n * seats} 人在岸上。能不能再添一条船？` : '最后有整条空船。试着撤走它，数数还有谁没上船。',
                why: `${people}÷${seats}＝4……${2 + v}。4 条坐满后，剩下 ${2 + v} 人也要过海，所以最少用 5 条船。`,
            },
            choose('为什么多一条？', '另一队的人数恰好能坐满 4 条船，他们也得加一条吗？',
                [['不用，岸上已经没有人了'], ['要，除法算完总要加 1', '想一想多出的船上有谁。加船的理由是什么？'],
                    ['不用，有人剩下也不用加', '再回到刚才的码头。没有位置的人怎样同时出发呢？']],
                '商表示装满几船。哪个数告诉你岸上还剩几个人？',
                '先看问题要什么。全部运完时，有余数才需要多一条船。若只问能坐满几条船，直接取整数商。', v),
            solve('饼干店只卖满盒', `${total} 块饼干每 ${size} 块装一盒。装满的盒子才能出售，剩下的留作试吃。`,
                [field('能出售', Math.floor(total / size), '盒', '最后一盒装满了吗？算一算几整盒用掉的饼干不超过总数。'),
                    field('试吃', total % size, '块', '从总块数中减去装进整盒的块数，余下的应比一盒少。')],
                '整盒数×每盒块数＋试吃块数＝总块数。试吃的不能算成整盒。',
                `${total}＝${size}×${5 + v}＋3。只能出售 ${5 + v} 盒，余下 3 块。这次余数有别的去处，不用多算一盒。`),
        ];
    }

    function round(v) {
        const low = [49, 99, 39][v], goal = low * 10000 + 5000;
        const tenThousands = 36 + v * 11, tail = [508, 6050, 5000][v];
        const n = tenThousands * 10000 + tail, near = Math.round(n / 10000);
        return [
            {
                kind: 'round', low, goal, title: '找到潮水的分界点',
                task: `潮汐仪把读数四舍五入到万位。在 ${low} 万到 ${low + 1} 万之间，最小读数是多少，才会显示 ${low + 1} 万？`,
                hint: '两端相差一万。试试正中间的读数，再往回退一格。',
                check: x => x < goal ? `离 ${low} 万更近，显示器还不会进位。` : '已经进位了。读数再小一点，能不能仍然进位？',
                why: `${goal} 到两端都差 5000。按四舍五入的约定，正好一半时向上进一。${goal - 1} 还约是 ${low} 万，${goal} 就约是 ${low + 1} 万。`,
            },
            choose('读数和显示一样大吗？', `潮汐仪测到 ${goal + 600} 次波动。哪一条记录最准确？`,
                [[`${goal + 600} ≈ ${low + 1} 万`], [`${goal + 600} ＝ ${low + 1} 万`, '把等号右边的万换成一，前后还完全相同吗？'],
                    [`${goal + 600} ≈ ${low} 万`, '保留到万位时，看看紧挨着它的千位是几。']],
                '先按离哪端近决定舍入，再想想读数有没有改变。',
                `千位是 5，要向万位进 1。尾数被省略了，用 ≈ 表示接近。只有像 ${(low + 1) * 10000}＝${low + 1} 万这样大小不变的改写才用等号。`, v + 1),
            solve('给图书馆报数', `藏书有 ${tenThousands} 个万和 ${tail} 个一。请给管理员精确数，再给校报一个四舍五入到万位的近似数。`,
                [field('精确数', n, '本', '个级要占四位，不足四位时在前面补 0。'),
                    field('约有', near, '万本', '看千位。满 5 向万位进 1，这里已经标了“万本”。')],
                `先写 ${tenThousands}×10000，再加 ${tail}。对照潮汐仪的中点。`,
                `${tenThousands} 万＋${tail}＝${n}。个级是 ${String(tail).padStart(4, '0')}，千位${tail >= 5000 ? '满 5，进一' : '不到 5，舍去尾数'}，所以 ${n}≈${near} 万。`),
        ];
    }

    function teams(v) {
        const a = 12 + v, b = 6 - v, goal = (a - b) / 2 + 1;
        const left = 17 + 2 * v, right = 10;
        return [
            {
                kind: 'teams', a, b, goal, title: '再调一人，谁先领先？',
                task: `甲队 ${a} 人，乙队 ${b} 人。把队员从甲调往乙，让乙队人数第一次超过甲队。要调得尽量少。`,
                hint: '先让两队一样多。此刻谁更多？再换一个人看看。',
                check: n => n > goal ? '乙队已经超过了。往回调一人，试试还能不能超过。'
                    : a - n === b + n ? '两队现在一样多。“超过”包括相等吗？' : '乙队还少。留意每次换队后，两队相差的人数怎样变。',
                why: `甲少 1 人，乙多 1 人，甲比乙多的人数就减少 2。调 ${goal - 1} 人只会相等，再调 1 人乙才超过甲。总数一直是 ${a + b} 人。`,
            },
            choose('同样多一个人，差怎么变？', '重新从最初的两队出发。假如乙队从场外请来 1 人，甲队不变，两队的人数差会怎样？',
                [['减少 1 人'], ['减少 2 人', '从场外加入时，甲队没有少掉那 1 人。'], ['保持不变', '乙队多了 1 人，甲队还和原来一样，重新比较一下。']],
                '分别看两队的人数发生了什么变化。',
                '转队时两边都变，差减少 2。新队员从场外加入，只有乙队变，差就只减少 1。先看谁在变，再算差。', v + 2),
            solve('奇数差会跳过相等吗？', `甲书架有 ${left} 本书，乙书架有 ${right} 本。最少移几本到乙架，才能使乙架的书更多？`,
                [field('至少移', (left - right + 1) / 2, '本', '试试少移一本，再分别算两架的本数。“更多”需要严格超过。')],
                `两架相差 ${left - right} 本。每移一本差减少 2，差能刚好变成 0 吗？`,
                `移 ${(left - right - 1) / 2} 本时甲仍多 1 本。再移 1 本，甲 ${left - (left - right + 1) / 2} 本、乙 ${right + (left - right + 1) / 2} 本。奇数差每次减 2 会跳过相等。`),
        ];
    }

    function harbor(v) {
        const boxes = 4 + v, bulbs = 13 * boxes, ships = Math.ceil(bulbs / 10);
        const base = [29, 39, 49][v], before = base * 10000 + 5000 - bulbs + 1;
        return [
            {
                ...split(v)[0], title: '帮港口备齐信号灯',
                task: `港口送来 ${boxes} 排信号灯，每排 13 盏。把每排分成整箱和零散两部分，一箱装 10 盏，整箱放左边。`,
                cols: 13,
                why: `${boxes}×(10＋3)＝${boxes * 10}＋${boxes * 3}＝${bulbs}。每排的零头合在一起，还能再装整箱！`,
            },
            {
                kind: 'pack', seats: 10, people: bulbs, cargo: true, goal: ships,
                title: '合并零头再装船', task: `${bulbs} 盏灯可以重新合装。每船最多 10 盏，同时送完至少要几条船？`,
                hint: '想想渡船码头的船员。把各排的零头放到一起装。如果还有零头，它也得上船。',
                check: n => n < ships ? `岸上还有 ${bulbs - n * 10} 盏灯。` : '有船空着，还能少用一条。',
                why: `${bulbs}÷10＝${ships - 1}……${bulbs % 10}。余下的灯也得送到，所以调来 ${ships} 条船。`,
            },
            solve('灯亮了，更新港口日志', `船队向东北到达信号塔，送来 ${bulbs} 盏灯。港口此前累计收到 ${before} 盏。加上今天的，四舍五入到万位，约有多少万盏？`,
                [field('累计约', base + 1, '万盏', '先把今天的灯加上，再看千位。不要先把原数取近似数。')],
                '想起潮汐观测站的数轴，给原来的数加上送达的盏数，看看是否越过了两整万的中点。',
                `${before}＋${bulbs}＝${before + bulbs}，刚刚超过 ${base} 万与 ${base + 1} 万的中点。准确计算后再取近似数，约为 ${base + 1} 万盏。`),
            choose('返航信号', '从码头到信号塔一直向东北行驶。信号塔亮了，原路返回要往哪边开？',
                [['西南'], ['东北', '这是送灯的去程方向，返航时观察点交换了。'], ['西北', '向西没错，再想想去程向北，回程该怎样走。']],
                '把去程的东、北两个方向分别反过来。', '东和西相对，北和南相对。返航向西南。你把分配律、余数、近似数和方向都用在同一次送灯任务里了。', v + 1),
        ];
    }

    function water(v) {
        const ml = [350, 600, 150][v], goal = 2000 + ml, g = [35, 80, 205][v];
        return [
            {
                kind: 'water', goal, title: '调出一天的淡水',
                task: `船上需要 2 升 ${ml} 毫升淡水。用三种量杯把水箱加到刚好，多了也能舀出来。`,
                hint: '把 2 升先换成毫升，再把零头分成 250 毫升和 50 毫升的几份。',
                check: n => n < goal ? '想想一只 1 升的量杯能装多少个 250 毫升。还差几小杯？' : '水太多了。保持整升不动，试着舀出多余的毫升数。',
                why: `每 1000 毫升合成 1 升。2 升就是 2000 毫升，再添 ${ml} 毫升，共 ${goal} 毫升。用的量杯可以不同，总量相同就行。`,
            },
            choose('换个量杯，水变多了吗？', '一壶水正好倒满 4 杯，每杯 250 毫升。改用 125 毫升的小杯，能倒满几杯？',
                [['8 杯，小杯容量减半，杯数翻倍'], ['2 杯，杯子变小，杯数也变少', '试着把一大杯分给两只小杯，原来有几大杯？'],
                    ['4 杯，一壶水的总量没变', '水量不变，每杯的容量却变了。4 小杯能装下原来的水吗？']],
                '把 250 毫升分成两个 125 毫升。',
                '4×250 和 8×125 都是 1000 毫升。测量同一壶水，单位越小，需要的单位个数越多。比较前要先统一单位。', v + 1),
            solve('从容量换到质量', `货车装着 4 吨 ${g} 千克的建材，限重 5 吨。最多还能装多少千克？`,
                [field('还能装', 1000 - g, '千克', '先把限重和已装质量都写成千克，再相减。1 吨是 1000 千克。')],
                '5 吨减 4 吨还剩 1 吨的额度，其中一部分已经用掉。',
                `把质量都换成千克。5000－(4000＋${g})＝${1000 - g} 千克。这里量的是轻重，不能拿毫升和千克直接比较。`),
        ];
    }

    function flags(v) {
        const base = 3 - v, add = 2 + v, used = 3 + v;
        return [
            {
                kind: 'flags', base, goal: add, count: 8, title: '补上帆布的颜色',
                task: `一面帆平均分成 8 条。蓝色占 ${base}/8，再把整面帆的 ${add}/8 染成金色。选出要染的布条。`,
                hint: '把整面帆当成 1，每一条都一样宽。分母是 8，要染多少条看分子。',
                check: n => n < add ? '金色还不够。题目要的是新增的金色部分，蓝色已经染好了。' : '金色太多了，选中的布条可以褪色。只数金色部分。',
                why: `每条占整面帆的 1/8。现在有 ${base} 条蓝色和 ${add} 条金色，共 5 个 1/8。${base}/8＋${add}/8＝5/8。`,
            },
            choose('为什么不能写成 5/16？', '有人把分母也加起来了。怎样用这面帆解释？',
                [['布条还是原来的 8 等份，每条的大小没变'], ['染了两种颜色，全帆就变成 16 份', '染色时有没有把每一条对半剪开？'],
                    ['5 条染了颜色，分母就写 5', '分母要看整面帆平均分成多少份，包括没上色的。']],
                '想象擦掉两种颜色，帆上还留着几等份？',
                '分母说的是每份有多大，分子数的是这样的份有几个。只有把原来的每一份再平分成两份，分母才会变成 16，此时染色部分也会变成 10 份。', v + 2),
            solve('一条彩带够不够？', `一条 1 米长的彩带平均剪成 10 段。装饰船头用了 ${used}/10 米，船尾又用了 2/10 米。还剩几段？剩下的占原长的几分之几？`,
                [field('剩下', 8 - used, '段', '整条有 10 段，把两次用掉的段数都减去。'),
                    field('占原长', [8 - used, 10], '', '每段占原长的 1/10。把剩下的段数放在分子上。')],
                '1 米就是 10 个 1/10 米。剩下的份数和每份的大小分开想。',
                `10－${used}－2＝${8 - used} 段。每段还是原长的 1/10，所以剩下原长的 ${8 - used}/10。`),
        ];
    }

    function angle(v) {
        const known = 65 + v * 10, goal = 180 - known, turn = 28 + v * 11;
        return [
            {
                kind: 'angle', known, goal, title: '让两束光铺满半圈',
                task: `左侧蓝光照亮 ${known}°。转动右边的金光，让两束光刚好接上，合成一个平角。试着改变光束长度。`,
                hint: '两束光共用一个顶点。只看开口的大小，不用管射得多远。一个平角是 180°。',
                check: n => n < goal ? '中间还有空隙。把两个角加起来，离半圈还差几度？' : '两束光重叠了。能不能把多照的角度转回去？',
                why: `一条直线在顶点两侧形成两条方向相反的射线。平角是 180°，所以右边要张开 180°－${known}°＝${goal}°，这是一个钝角。`,
            },
            choose('灯光照得更远，角会变吗？', '开口不动，只把两条边画得更长，量角器会读出怎样的角？',
                [['一样大，两边的方向都没有变'], ['更大，照亮的面积变大了', '面积可以变大。量角器读的是两条边之间张开的程度。'],
                    ['更小，光被拉长了', '沿同一条射线向远处延长，它的方向有没有改变？']],
                '把量角器的中心对准顶点，让零刻度线对准一条边，再看另一条边经过哪个刻度。',
                '角由从同一个顶点引出的两条射线组成。射线可以一直延伸，角的大小只随张开的程度改变。', v),
            solve('从平角换到直角', `一条小船原本朝东，想向左转到正北。船头已经向左转了 ${turn}°，还要沿同一方向转几度？`,
                [field('还要转', 90 - turn, '°', '从正东到正北是四分之一圈。想一想，这一次整体还是平角吗？')],
                '一整圈是 360°，四分之一圈是 90°。',
                `正东与正北之间是直角。90°－${turn}°＝${90 - turn}°。和灯光一样，用整体角减去已知角，先认清整体。`),
        ];
    }

    function market(v) {
        const count = 10, goal = 6 + v, price = count + 4 * goal;
        const vehicles = 12 + v, cars = 5 + v, wheels = 2 * vehicles + cars * 2;
        return [
            {
                kind: 'market', count, goal, title: '正好付清修灯费',
                task: `要用 10 枚贝壳币，刚好付 ${price} 元。每枚只能是 1 元或 5 元。把一些小币换成大币，数量不变。`,
                hint: '先把 10 枚全当成 1 元。每换一枚，少了 1 元又多了 5 元，实际多多少钱？',
                check: n => n < goal ? `还差 ${price - count - 4 * n} 元。再换一次，看看总价增加了多少。` : '付多了，把一枚 5 元换回 1 元，总价减少多少？',
                why: `先全放 1 元，一共 10 元。每次替换多 5－1＝4 元。一共还差 ${price - count} 元，换 ${goal} 次就好。验算一下，${goal}×5＋${count - goal}＝${price}。`,
            },
            choose('柜台的新价签', '还是 10 枚 1 元或 5 元的币，能刚好付 33 元吗？',
                [['不能，比 10 元多出的 23 元不能分成整组的 4 元'], ['可以，33 元在 10 元和 50 元之间', '从 10 元开始，每加 4 元记一个数。30 元的下一个数是多少？'],
                    ['可以，再多放 1 枚 1 元币就够了', '先核对硬币总数。题目规定必须刚好 10 枚。']],
                '把可能的钱数从小到大排一排，每隔多少元出现一次？',
                '有些总价根本凑不出。10＋4×5＝30，10＋4×6＝34，中间没有 33。总数不变时，有顺序地换就能做到不重不漏。', v + 1),
            solve('停车场里只有车轮线索', `有 ${vehicles} 辆车，每辆要么是两轮车，要么是四轮车，共 ${wheels} 个车轮。四轮车有几辆？`,
                [field('四轮车', cars, '辆', '先想象全是两轮车。换成一辆四轮车，只多出几个轮子？')],
                `全是两轮车时有 ${vehicles * 2} 个轮子。把多出来的轮子每 2 个分成一组。`,
                `(${wheels}－${vehicles}×2)÷(4－2)＝${cars} 辆。验算，${cars} 辆四轮车和 ${vehicles - cars} 辆两轮车，正好共 ${wheels} 个轮子。`),
        ];
    }

    function beacon(v) {
        const count = 8, high = 3 + v, cells = count + 4 * high;
        const ml = [250, 300, 350][v], total = 6 * ml;
        const angleStep = angle(v)[0];
        return [
            {
                kind: 'market', count, goal: high, batteries: true, title: '第一步，配齐电池',
                task: `补给船有 ${count} 个电池盒，装小盒能放 1 节，换大盒能放 5 节。让所有盒子装满，刚好带上 ${cells} 节电池。`,
                hint: '先当成全是小盒。想起贝壳集市了吗？每次换盒都增加相同的容量。',
                check: n => n < high ? '容量还不够。换一个大盒，空间会多几节？' : '总容量超过了电池数。把大盒换回小盒试试。',
                why: `每次换盒多装 4 节，(${cells}－${count})÷4＝${high}。${high} 个大盒和 ${count - high} 个小盒正好装满。`,
            },
            {
                ...water(v)[0], goal: total, title: '第二步，备好饮水',
                task: `随船的 8 人中，3/4 留在灯塔值班。每位值班员分 ${ml} 毫升饮用水。请为他们量出刚好的总量。`,
                hint: '像分彩帆一样，把 8 人平均分成 4 组，取其中 3 组。先算值班人数，再乘每人用水量。1 升是 1000 毫升。',
                check: n => n < total ? '水还不够。8 人的四分之一是几人？要取这样的 3 份。' : '水多了。只有留在灯塔的三份人需要用水。',
                why: `8÷4×3＝6 人，6×${ml}＝${total} 毫升。先找出整体，再算每份和取了几份。`,
            },
            {
                ...angleStep, title: '第三步，照亮回家的航道',
                task: `满电后，灯塔要照亮从正西经过正北到正东的海面。西边已经照亮 ${angleStep.known}°，调好东边的光束，让两束光正好相接。`,
                hint: '西和东是相反的方向。从西经过北到东共转了几度？',
                why: `正西和正东相反，两边要合成 180°。180°－${angleStep.known}°＝${angleStep.goal}°。从换电池盒到分饮用水，再到调灯光，每次都要先弄清哪个总量固定。`,
            },
        ];
    }

    const builders = { split, sail, pack, round, teams, harbor, water, flags, angle, market, beacon };
    window.mathJourneyLevels = { routes, stops, directions, build: (id, roundNumber = 0) => builders[id](roundNumber % 3) };
})();
