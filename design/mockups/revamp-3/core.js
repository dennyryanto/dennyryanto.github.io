const {gsap, ScrollTrigger, SplitText, Flip, CustomEase, Draggable, Observer, THREE, RoundedBoxGeometry, RoomEnvironment} = LIB, IMG = window.IMG; // IMG[id] = {src, w, h}
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches, DIR = {}, site = document.getElementById('site');
let bin = []; // cleanups, run when the visitor changes route
const on = (t, e, f, o) => { t.addEventListener(e, f, o); bin.push(() => t.removeEventListener(e, f, o)); };
const pic = (id, alt = '', cls = '') => `<img class="${cls}" src="${IMG[id].src}" width="${IMG[id].w}" height="${IMG[id].h}" alt="${alt}">`;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t;
