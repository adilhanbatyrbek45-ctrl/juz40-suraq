/* JUZ40 · мотивация слайдтары (24 шаблон, пән түсімен). Әр жүктеудің ең соңында біреуі шығады. */
(() => {
const COLORS = {'': '#17404E', hist: '#AE2A00', math: '#1B36B0', bio: '#008240', chem: '#007EFF', ms: '#19A9B9',
  geom: '#00998A', geo: '#00427B', wh: '#F07336', adeb: '#BB8E52', kaz: '#B64863', law: '#007069', phys: '#863E98', rus: '#5364AF', eng: '#FF5678', lit: '#007069'};
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { const x = hex(a), y = hex(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
const lg = new Image(); lg.src = 'assets/logo.png';
const lgCache = {};
function logo(color) {
  if (!lg.complete || !lg.naturalWidth) return 'assets/logo.png';
  if (!lgCache[color]) {
    const c = document.createElement('canvas'); c.width = lg.naturalWidth; c.height = lg.naturalHeight;
    const x = c.getContext('2d'); x.drawImage(lg, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = color; x.fillRect(0, 0, c.width, c.height);
    lgCache[color] = c.toDataURL();
  }
  return lgCache[color];
}

/* ---------- сызбалар: 800×640 өріс; c — негізгі, m — орташа, p — ашық ---------- */
const P = (d, f, e = '') => `<path d="${d}" fill="${f}" ${e}/>`;
const L = (d, s, w, e = '') => `<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const C = (x, y, r, f, e = '') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const R = (x, y, w, h, rx, f, e = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" ${e}/>`;
const E = (x, y, a, b, f, e = '') => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${e}/>`;
const many = (n, f) => Array.from({length: n}, (_, i) => f(i)).join('');
const star = (x, y, r, f) => P(`M${x} ${y - r}Q${x} ${y} ${x + r} ${y}Q${x} ${y} ${x} ${y + r}Q${x} ${y} ${x - r} ${y}Q${x} ${y} ${x} ${y - r}Z`, f);
const openBook = (y, c) => P(`M200 ${y}C280 ${y - 25} 350 ${y - 23} 400 ${y + 11}C450 ${y - 23} 520 ${y - 25} 600 ${y}V${y + 45}C520 ${y + 23} 450 ${y + 27} 400 ${y + 57}C350 ${y + 27} 280 ${y + 23} 200 ${y + 45}Z`, '#fff', `stroke="${c}" stroke-width="8" stroke-linejoin="round"`) + L(`M400 ${y + 11}V${y + 55}`, c, 6);
const ART = {
  tree: (c, m, p) => L('M405 545C390 470 420 410 395 300', mix(c, '#3b2620', .55), 32) + L('M400 420C340 370 300 360 240 290M402 380C460 330 500 330 580 250M398 340C375 280 380 230 345 165M400 345C425 280 445 215 495 170', mix(c, '#3b2620', .55), 14)
    + many(130, i => { const a = i * 2.39996, d = Math.sqrt((i + .5) / 130), x = 400 + Math.cos(a) * 290 * d, y = 225 + Math.sin(a) * 165 * d, s = 13 + (i * 7) % 11, col = [c, mix(c, '#ffffff', .25), mix(c, '#ffffff', .45), mix(c, '#ffffff', .62)][(i * 5) % 4];
      return many(5, k => { const t = k * 1.2566 + i; return C((x + Math.cos(t) * s * .75).toFixed(1), (y + Math.sin(t) * s * .75).toFixed(1), (s * .66).toFixed(1), col); }) + C(x.toFixed(1), y.toFixed(1), (s * .34).toFixed(1), '#FFE9A8'); }) + openBook(550, c),
  compass: (c, m, p) => C(400, 340, 290, p) + C(400, 68, 30, 'none', `stroke="${m}" stroke-width="16"`) + C(400, 340, 240, '#fff', `stroke="${m}" stroke-width="20"`)
    + many(48, i => L('M400 118v' + (i % 6 ? 12 : 24), c, i % 6 ? 2 : 4, `transform="rotate(${i * 7.5} 400 340)"`))
    + [45, 135, 225, 315, 90, 180, 270].map(a => P(`M400 ${a % 90 ? 250 : 200}L424 340H376Z`, m, `opacity=".65" transform="rotate(${a} 400 340)"`)).join('') + P('M400 140L436 340H364Z', c, 'transform="rotate(20 400 340)"') + C(400, 340, 20, '#fff', `stroke="${c}" stroke-width="9"`),
  walker: (c, m, p, k) => C(400, 330, 250, m, 'opacity=".25"') + many(9, i => L(`M400 420L${-200 + i * 150} 640`, k, 2, 'opacity=".18"')) + L('M30 500Q400 410 770 500M0 565Q400 450 800 565', k, 2, 'opacity=".18"')
    + P('M405 520L520 590Q570 615 545 632Q515 645 490 610L385 525Z', '#000', 'opacity=".25"') + C(400, 250, 40, k) + P('M366 300Q400 285 434 300L446 420H354Z', k) + L('M366 315L338 420M434 315L462 415', k, 24) + L('M382 425L368 535M420 425L440 515', k, 36),
  mountain: (c, m, p) => C(490, 220, 200, p) + P('M30 580L280 250L420 430L490 160L780 580Z', m, 'opacity=".55"') + P('M10 580L220 350L310 450L490 160L720 580Z', c) + P('M490 160L433 252L472 232L498 270L525 232L545 260Z', '#fff')
    + L('M140 580C290 550 240 490 370 470S400 390 440 360S445 270 488 185', '#fff', 8, 'stroke-dasharray="3 22"') + L('M490 160V70', c, 9) + P('M494 72L590 100L494 132Z', c) + R(0, 577, 800, 7, 3, m),
  rocket: (c, m, p, k) => many(14, i => star(60 + (i * 197) % 690, 40 + (i * 131) % 520, 8 + (i % 3) * 6, k)) + `<g transform="rotate(35 400 320)">` + P('M400 80C490 150 500 300 465 430H335C300 300 310 150 400 80Z', '#fff') + P('M335 330L265 450L345 420ZM465 330L535 450L455 420Z', m) + C(400, 240, 48, c, `stroke="${m}" stroke-width="14"`) + R(355, 432, 90, 28, 8, m) + P('M362 468Q400 610 438 468Z', '#FFB347') + P('M381 468Q400 550 419 468Z', '#FFE08A') + '</g>' + C(200, 540, 46, m, 'opacity=".45"') + C(150, 570, 34, m, 'opacity=".35"'),
  bulb: (c, m, p) => C(400, 270, 250, p) + many(9, i => L('M400 30V75', m, 12, `transform="rotate(${-120 + i * 30} 400 270)"`)) + P('M400 115C490 115 555 180 555 265C555 340 490 370 475 440H325C310 370 245 340 245 265C245 180 310 115 400 115Z', '#fff', `stroke="${c}" stroke-width="12"`)
    + L('M360 440L345 300L375 330L400 295L425 330L455 300L440 440', m, 9) + R(330, 462, 140, 24, 12, c) + R(340, 497, 120, 24, 12, c) + P('M365 532H435Q430 565 400 567Q370 565 365 532Z', c),
  target: (c, m, p) => C(380, 330, 280, p) + C(380, 330, 225, '#fff', `stroke="${c}" stroke-width="34"`) + C(380, 330, 140, 'none', `stroke="${m}" stroke-width="34"`) + C(380, 330, 52, c) + L('M382 328L660 90', mix(c, '#000000', .35), 14) + P('M640 108L650 40L690 20L682 75L738 70L712 108Z', m) + P('M380 330L398 282L430 318Z', mix(c, '#000000', .35)),
  hourglass: (c, m, p) => C(400, 320, 280, p) + R(240, 60, 320, 40, 14, c) + R(240, 540, 320, 40, 14, c) + P('M275 100H525C525 220 430 270 430 320S525 420 525 540H275C275 420 370 370 370 320S275 220 275 100Z', '#fff', `stroke="${m}" stroke-width="12"`)
    + P('M316 185H484C465 240 415 265 400 300C385 265 335 240 316 185Z', m) + L('M400 305V470', m, 7, 'stroke-dasharray="4 14"') + P('M295 530C305 470 360 455 400 430C440 455 495 470 505 530Z', m),
  sprout: (c, m, p) => C(400, 270, 240, p) + P('M290 440H510L482 590H318Z', c) + R(268, 405, 264, 50, 14, mix(c, '#000000', .18)) + L('M400 405C400 330 395 270 402 195', m, 18)
    + P('M398 290C300 300 240 245 230 160C330 150 392 200 398 290Z', m) + P('M403 235C410 130 480 80 580 90C575 190 500 245 403 235Z', c) + L('M398 290C360 250 310 210 265 190M403 235C445 195 500 140 545 120', '#fff', 5) + star(190, 330, 22, m) + star(610, 300, 30, m),
  bridge: (c, m, p) => C(400, 250, 220, p) + P('M0 470H190V640H0ZM610 470H800V640H610Z', c) + L('M180 470Q400 300 620 470', c, 22) + L('M180 420Q400 250 620 420', m, 12) + many(9, i => { const t = (i + 1) / 10, x = 180 + 440 * t, y = 470 - 340 * t * (1 - t); return L(`M${x} ${y}V${y - 50}`, m, 9); })
    + L('M210 545q30 -20 60 0t60 0t60 0t60 0t60 0t60 0M250 600q30 -20 60 0t60 0t60 0t60 0t60 0', m, 8) + L('M660 470V350', c, 8) + P('M664 352L740 375L664 400Z', c),
  sunrise: (c, m, p) => many(11, i => L('M400 90V150', m, 14, `transform="rotate(${-75 + i * 15} 400 420)"`)) + P('M220 420A180 180 0 0 1 580 420Z', c) + P('M0 430Q200 350 420 440T800 420V640H0Z', m, 'opacity=".55"') + P('M0 500Q260 420 500 510T800 490V640H0Z', c) + L('M150 190q22 -24 44 0q22 -24 44 0M590 160q18 -20 36 0q18 -20 36 0', c, 7),
  plane: (c, m, p) => C(400, 320, 270, p) + L('M60 560C190 590 330 520 290 430S160 410 220 470S420 470 450 390', m, 7, 'stroke-dasharray="4 20"') + P('M720 120L250 280L400 350Z', c) + P('M720 120L400 350L520 500Z', m) + P('M400 350L405 470L455 415Z', mix(c, '#000000', .3)) + star(170, 170, 26, m) + star(650, 500, 20, m),
  door: (c, m, p) => P('M270 580V110Q270 80 300 80H500Q530 80 530 110V580Z', '#FFF3C4', `stroke="${c}" stroke-width="18"`) + P('M279 89L420 150V640L279 580Z', c) + C(392, 380, 14, '#fff') + P('M430 585H525L720 640H440Z', '#FFE9A8', 'opacity=".75"') + L('M120 580H260M545 580H690', m, 10) + star(610, 220, 40, m) + star(160, 300, 28, m) + star(650, 390, 18, m),
  key: (c, m, p) => C(400, 320, 280, p) + `<g transform="rotate(-35 400 320)">` + C(230, 320, 110, 'none', `stroke="${c}" stroke-width="56"`) + R(330, 292, 360, 56, 20, c) + R(580, 340, 40, 90, 10, c) + R(650, 340, 40, 66, 10, c) + '</g>' + star(590, 140, 38, m) + star(220, 530, 30, m) + star(660, 440, 20, m),
  books: (c, m, p) => C(400, 290, 260, p) + [[190, 500, 420, c], [235, 428, 360, m], [205, 356, 380, mix(c, '#000000', .2)], [255, 284, 310, mix(c, '#ffffff', .25)]].map(([x, y, w, f]) => R(x, y, w, 66, 10, f) + R(x + 40, y + 14, 16, 38, 4, '#fff', 'opacity=".8"') + R(x + w - 70, y + 14, 16, 38, 4, '#fff', 'opacity=".8"')).join('')
    + P('M400 280C350 280 340 220 360 180C375 200 400 185 400 185C400 185 425 200 440 180C460 220 450 280 400 280Z', c) + L('M400 190Q396 140 435 120', m, 10) + L('M120 570H680', m, 10),
  cap: (c, m, p) => C(400, 310, 270, p) + P('M255 290V430Q400 520 545 430V290L400 360Z', mix(c, '#000000', .2)) + P('M400 140L700 265L400 390L100 265Z', c) + C(400, 265, 18, m) + L('M400 265L620 295V440', m, 11) + P('M605 430H635L655 520H585Z', m) + many(12, i => R(70 + (i * 173) % 650, 40 + (i * 89) % 120 + (i % 2) * 420, 16, 34, 5, i % 2 ? c : m, `transform="rotate(${i * 37} ${78 + (i * 173) % 650} ${57 + (i * 89) % 120 + (i % 2) * 420})"`)),
  cup: (c, m, p) => C(400, 290, 260, p) + L('M275 160H195C195 270 240 310 300 310M525 160H605C605 270 560 310 500 310', m, 26) + P('M270 110H530C530 280 480 370 400 385C320 370 270 280 270 110Z', c) + R(375, 375, 50, 100, 6, c) + R(310, 470, 180, 40, 10, m) + R(270, 515, 260, 60, 12, c) + P('M400 170L422 220L476 224L435 259L448 312L400 283L352 312L365 259L324 224L378 220Z', '#fff'),
  lighthouse: (c, m, p, k) => many(16, i => star(40 + (i * 211) % 720, 30 + (i * 97) % 300, 7 + (i % 3) * 4, k)) + P('M400 170L20 80V270ZM400 170L780 80V270Z', '#FFE9A8', 'opacity=".35"') + P('M345 220H455L490 560H310Z', '#fff') + P('M338 290H462L469 355H331ZM325 420H475L482 485H318Z', m)
    + R(330, 200, 140, 24, 8, m) + R(360, 140, 80, 64, 8, '#FFE08A') + P('M345 140Q400 70 455 140Z', m) + P('M200 590Q270 520 400 545T600 590Z', mix(c, '#000000', .35)) + L('M60 610q30 -20 60 0t60 0t60 0t60 0t60 0t60 0t60 0t60 0t60 0t60 0t60 0', m, 8),
  puzzle: (c, m, p) => C(400, 320, 280, p) + [[200, 130, c, 0, 0], [405, 130, m, 0, 1], [200, 335, m, 1, 0], [405, 335, c, 1, 1]].map(([x, y, f, r, q]) => { const g = q && r ? 'transform="translate(45 45) rotate(10 500 430)"' : ''; return `<g ${g}>` + R(x, y, 195, 195, 16, f) + C(q ? x : x + 195, y + 97, 34, q ? '#fff' : f) + '</g>'; }).join(''),
  clock: (c, m, p) => C(400, 340, 280, p) + L('M230 130L170 190M570 130L630 190', c, 46) + L('M270 540L225 600M530 540L575 600', c, 26) + C(400, 340, 220, '#fff', `stroke="${c}" stroke-width="30"`) + many(12, i => L('M400 150v24', m, 9, `transform="rotate(${i * 30} 400 340)"`)) + L('M400 340V205', c, 18) + L('M400 340L505 395', m, 18) + C(400, 340, 18, c),
  stairs: (c, m, p) => C(560, 200, 170, p) + many(5, i => R(90 + i * 125, 500 - i * 80, 125, 80 + i * 80, 8, i % 2 ? m : c)) + C(285, 325, 30, c) + L('M285 362L300 420M300 420L275 485M300 420L345 455M290 380L335 395L365 370M290 380L245 410', c, 18) + P('M650 40L672 92L728 96L685 132L699 187L650 157L601 187L615 132L572 96L628 92Z', c),
  balloon: (c, m, p) => C(400, 290, 270, p) + P('M400 60C530 60 620 150 620 265C620 370 500 420 445 470H355C300 420 180 370 180 265C180 150 270 60 400 60Z', c) + P('M400 60C330 100 300 180 300 265C300 360 350 420 378 470H422C450 420 500 360 500 265C500 180 470 100 400 60Z', m) + L('M365 475L370 530M435 475L430 530', c, 7) + R(355, 530, 90, 70, 12, mix(c, '#000000', .25))
    + [[110, 470, 1], [660, 140, .8], [660, 500, 1.1]].map(([x, y, s]) => E(x, y, 55 * s, 24 * s, m, 'opacity=".4"') + E(x + 30 * s, y - 16 * s, 34 * s, 24 * s, m, 'opacity=".4"')).join(''),
  signs: (c, m, p) => C(400, 290, 260, p) + R(382, 110, 36, 470, 12, mix(c, '#000000', .25)) + P('M250 150H560L625 200L560 250H250Z', c) + P('M550 285H240L175 335L240 385H550Z', m) + L('M290 200H520M290 335H500', '#fff', 14, 'stroke-dasharray="70 26"') + P('M150 580Q400 535 650 580Z', m) + star(160, 160, 26, m) + star(640, 420, 30, c),
  butterfly: (c, m, p) => C(400, 320, 280, p) + [1, -1].map(s => `<g transform="translate(400 320) scale(${s} 1)">` + P('M15 -20C60 -200 260 -230 270 -120C280 -20 150 20 15 10Z', c) + P('M15 20C140 10 240 70 200 150C160 230 50 160 15 40Z', m) + C(180, -110, 34, '#fff', 'opacity=".8"') + C(135, 95, 22, '#fff', 'opacity=".8"') + '</g>').join('')
    + R(383, 250, 34, 190, 17, mix(c, '#000000', .35)) + C(400, 235, 30, mix(c, '#000000', .35)) + L('M390 210Q370 150 330 140M410 210Q430 150 470 140', mix(c, '#000000', .35), 8)
};

/* [сызба, орналасу: c — ортада · l — сызба сол жақта · r — оң жақта, қара фон, негізгі сөз, түсті сөз, қосымша] */
const T = [
  ['tree', 'c', 0, 'Шаршасаң демалуды үйрен,|берілуді емес.', 'Берілмеймін деп уәде бер!'],
  ['compass', 'l', 0, 'Баяу жүрсең де,', 'бағытыңнан|тайма.', 'Сенің қолыңнан келеді.'],
  ['walker', 'r', 1, 'Бүгінгі|ең ауыр қадам —|ертеңгі|ең үлкен жеңіс.', 'Тоқтама.'],
  ['mountain', 'r', 0, 'Қиын есеп —|өсудің басы.', 'Бүгін шеш,|ертең жеңесің!'],
  ['rocket', 'l', 1, 'Арман биік болса,', 'еңбек те|биік болсын.'],
  ['bulb', 'c', 0, 'Бүгін оқыған бір бет —', 'ертеңгі бір балл.'],
  ['target', 'r', 0, 'Мақсатың|анық болса,', 'жол міндетті|түрде табылады.'],
  ['hourglass', 'l', 0, 'Уақыт|күтпейді.', 'Дәл қазір|баста!'],
  ['sprout', 'c', 0, 'Кішкентай қадам да —', 'алға басқан қадам.'],
  ['bridge', 'r', 0, 'Қателесуден|қорықпа,', 'тоқтап қалудан|қорық.'],
  ['sunrise', 'c', 0, 'Таңғы талпыныс —', 'кешкі қуаныш.'],
  ['plane', 'l', 0, 'Арманың ұшсын|десең,', 'еңбегіңнен|қанат жаса.'],
  ['door', 'r', 0, 'Мүмкіндік есігі', 'дайын адамға|ашылады.'],
  ['key', 'l', 0, 'Білім —', 'барлық есікті|ашатын кілт.'],
  ['books', 'c', 0, 'Бір тақырып, бір тест, бір күн —', 'нәтиже осылай жиналады.'],
  ['cap', 'r', 0, 'Грант —|кездейсоқтық емес,', 'күнделікті|еңбектің жемісі.'],
  ['cup', 'l', 0, 'Өзіңе сен.', 'Сен ойлағаннан да|мықтысың!'],
  ['lighthouse', 'r', 1, 'Қиын сәтте де', 'үмітіңнің шамын|сөндірме.'],
  ['puzzle', 'l', 0, 'Әр шешілген тест —', 'жеңістің тағы|бір бөлшегі.'],
  ['clock', 'r', 0, 'Бүгін шыда,', 'ертең|мақтанасың!'],
  ['stairs', 'l', 0, 'Биікке шығу үшін', 'бірінші|баспалдақтан баста.'],
  ['balloon', 'r', 0, 'Кеше мүмкін емес|көрінген нәрсе', 'бүгін қолыңнан|келеді.'],
  ['signs', 'c', 0, 'Жеңіл жолды емес,', 'дұрыс жолды таңда.'],
  ['butterfly', 'l', 0, 'Өзгеріс бірден|болмайды,', 'бірақ ол бүгіннен|басталады.']
];

function slide([art, lay, dark, a, b, sub], n, base, page) {
  const c = dark ? mix(base, '#ffffff', .12) : base, m = mix(base, '#ffffff', dark ? .5 : .4), p = dark ? 'none' : mix(base, '#ffffff', .91);
  const ink = dark ? '#ffffff' : '#151515', acc = dark ? mix(base, '#ffffff', .68) : base, line = dark ? mix(base, '#ffffff', .55) : base;
  const s = document.createElement('div'); s.className = 'slide motiv';
  const bg = dark
    ? `<defs><radialGradient id="mg${n}" cx="${lay === 'r' ? .72 : .28}" cy=".58" r=".62"><stop offset="0" stop-color="${mix(base, '#000000', .08)}"/><stop offset="1" stop-color="${mix(base, '#000000', .74)}"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#mg${n})"/>`
    : `<rect width="1920" height="1080" fill="#fff"/>` + (n % 3 === 2 ? P('M0 900C420 780 760 1010 1180 920S1740 800 1920 830V1080H0Z', base, 'opacity=".08"') : '');
  const ax = lay === 'c' ? [560, 70, 800, 640] : lay === 'l' ? [110, 170, 850, 680] : [960, 170, 850, 680];
  const ink2 = dark ? (art === 'walker' ? mix(base, '#000000', .85) : '#ffffff') : ink;
  s.innerHTML = `<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">${bg}`
    + `<svg x="${ax[0]}" y="${ax[1]}" width="${ax[2]}" height="${ax[3]}" viewBox="0 0 800 640" overflow="visible">${ART[art](c, m, p, ink2)}</svg>`
    + `<path d="M870 1040H76Q40 1040 40 1004V76Q40 40 76 40H1844Q1880 40 1880 76V1004Q1880 1040 1844 1040H1050" fill="none" stroke="${line}" stroke-width="5" stroke-linecap="round"/></svg>`;
  const div = (css, text) => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;font-weight:700;' + css; d.textContent = text; s.appendChild(d); return d; };
  const img = document.createElement('img'); img.src = logo(dark ? '#ffffff' : base);
  img.style.cssText = `position:absolute;height:48px;top:92px;left:${lay === 'c' || lay === 'l' ? 1662 : 100}px`; s.appendChild(img);
  const al = a.split('|'), bl = b.split('|'), longest = Math.max(...al.concat(bl).map(x => x.length));
  const w = lay === 'c' ? 1700 : 800, max = lay === 'c' ? 62 : 72, size = Math.min(max, Math.floor(w / (longest * .74)));
  const lh = Math.round(size * 1.28), h = (al.length + bl.length) * lh + (sub ? 96 : 0);
  const x = lay === 'c' ? 110 : lay === 'l' ? 990 : 130, align = lay === 'c' ? 'center' : 'left';
  let y = lay === 'c' ? 740 + Math.max(0, (240 - h) / 2) : Math.round((1080 - h) / 2);
  const line1 = (t, col) => { div(`left:${x}px;top:${y}px;width:${lay === 'c' ? 1700 : 840}px;text-align:${align};font-size:${size}px;line-height:${lh}px;white-space:nowrap;text-transform:uppercase;color:${col}`, t); y += lh; };
  al.forEach(t => line1(t, ink)); bl.forEach(t => line1(t, acc));
  if (sub) div(`left:${x}px;top:${y + 48}px;font-size:36px;font-weight:500;color:${dark ? '#ffffff' : '#444444'}`, sub);
  div(`left:860px;top:1018px;width:200px;text-align:center;font-size:34px;line-height:44px;color:${line}`, String(page));
  return s;
}
window.motivSlide = (i, cls, page) => slide(T[i], i + 1, COLORS[cls || ''] || COLORS[''], page);
window.MOTIV_COUNT = T.length;
})();
