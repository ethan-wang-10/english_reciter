// One neighbourhood, ten minutes, one kind of trip. At ¥20 the baseline
// demand and supply are both 10 orders. Offsets are changes at *every* price.
export const limits = {
    price: [12, 28, 1],
    demand: [-6, 6, 2],
    supply: [-6, 6, 2],
};

export function adjust(key, value, comparison = false) {
    const [min, max, step] = limits[key];
    const tick = comparison && key === 'price' ? 4 : step;
    return Math.max(min, Math.min(max, Math.round(value / tick) * tick));
}

export function quantity(side, price, offset = 0, response = 1) {
    const change = side === 'demand' ? 20 - price : price - 20;
    return Math.max(0, 10 + offset + response * change);
}

export function market({ price, demand, supply }) {
    const wanted = quantity('demand', price, demand);
    const offered = quantity('supply', price, supply);
    const balance = 20 + (demand - supply) / 2;
    return {
        wanted, offered,
        rides: Math.min(wanted, offered),
        waiting: Math.max(0, wanted - offered),
        idle: Math.max(0, offered - wanted),
        balance, balancedRides: quantity('demand', balance, demand),
    };
}

// Compare two groups from the very same price and quantity, on the same axes.
export function compare(side, price) {
    const flexible = quantity(side, price);
    const rigid = quantity(side, price, 0, .25);
    return {
        flexible, rigid,
        pricePercent: (price - 20) * 5,
        flexiblePercent: (flexible - 10) * 10,
        rigidPercent: (rigid - 10) * 10,
    };
}

// Leave each reading on screen while it is spoken. Transition just before
// the next cue, so seeking to a caption gives its exact quantities.
export function narrationFrames(cues) {
    const frames = [cues[0].slice(0, 4)];
    for (let i = 1; i < cues.length; i++) {
        const [at, ...state] = cues[i].slice(0, 4);
        const previous = cues[i - 1];
        if (state.every((value, j) => value === previous[j + 1])) continue;
        const span = Math.min(1.35, (at - previous[0]) * .3);
        frames.push([at - span, ...previous.slice(1, 4)], [at, ...state]);
    }
    return frames;
}

// Each keyframe is [seconds, fare, demand change, supply change]. The street,
// chart and transcript all use this same clock, including after a backwards seek.
export function frameAt(frames, seconds, comparison = false) {
    const end = frames.findIndex(([at]) => at > seconds);
    const to = end < 0 ? frames[frames.length - 1] : frames[end];
    const from = end <= 0 ? to : frames[end - 1];
    const t = to === from ? 0 : (seconds - from[0]) / (to[0] - from[0]);
    const read = (key, index) => adjust(key, from[index] + (to[index] - from[index]) * t, comparison);
    return { price: read('price', 1), demand: read('demand', 2), supply: read('supply', 3) };
}
