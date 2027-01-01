const coatPic = {}; function coatIm() { const k = JSON.stringify(me.coat); return coatPic[k] ??= (() => { const i = new Image(); i.src = 'data:image/svg+xml;utf8,' + encodeURIComponent(coat(me.coat).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="236" ')); return i; })(); }
const KC = { french: ['#24418f', '#e9c04a'], english: ['#b3262a', '#f0e6d0'], scottish: ['#2f78b7', '#f4f1e6'], aztec: ['#1f7f6a', '#e9c04a'], ming: ['#d9a21b', '#a52019'] };
function coatAt(x, y, w) { const i = coatIm(); if (i.naturalWidth) cx.drawImage(i, x - w / 2, y - w * .59, w, w * 1.18); }
function shade(x, y, l, w) { cx.save(); cx.strokeStyle = '#0a120655'; cx.lineWidth = w; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + l, y + l * .42); cx.stroke(); cx.restore(); }
function ribbon(x, y, t, w = 104, h = 25) { // a strip of parchment with folded tails
  cx.save(); cx.lineJoin = 'round'; cx.strokeStyle = '#3a2410'; cx.lineWidth = 2;
  for (const d of [-1, 1]) { cx.beginPath(); cx.moveTo(x + d * (w / 2 - 9), y + 5); cx.lineTo(x + d * (w / 2 + 15), y + 7); cx.lineTo(x + d * (w / 2 + 7), y + 7 + h / 2); cx.lineTo(x + d * (w / 2 + 15), y + 7 + h); cx.lineTo(x + d * (w / 2 - 9), y + 5 + h); cx.closePath(); cx.fillStyle = '#c9ab72'; cx.fill(); cx.stroke(); }
  const q = cx.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, '#fbf1d6'); q.addColorStop(1, '#e6cf9c'); cx.beginPath(); cx.moveTo(x - w / 2, y + 2); cx.quadraticCurveTo(x, y - 5, x + w / 2, y + 2); cx.lineTo(x + w / 2, y + h + 2); cx.quadraticCurveTo(x, y + h - 5, x - w / 2, y + h + 2); cx.closePath(); cx.fillStyle = q; cx.fill(); cx.stroke();
  cx.font = `700 ${h * .84}px ${getComputedStyle(document.documentElement).getPropertyValue('--black') || 'serif'}`; cx.textAlign = 'center'; cx.fillStyle = '#9b1f1a'; cx.fillText(t, x, y + h * .73); cx.restore();
}
function standard(x, y, s = 1, shield = true) { // a war banner hung from a crossbar, in the kingdom's colors with the player's own arms
  const [a, b] = KC[g.teams[0].civ], t = performance.now() / 900, H = 150 * s, W = 58 * s, L = 84 * s, top = y - H;
  shade(x, y, 78 * s, 6 * s); cx.save(); cx.lineJoin = 'round';
  const wood = (x0, y0, x1, y1, w) => { cx.lineCap = 'round'; cx.strokeStyle = '#24160a'; cx.lineWidth = w + 2.4; cx.beginPath(); cx.moveTo(x0, y0); cx.lineTo(x1, y1); cx.stroke(); cx.strokeStyle = '#8a5a2c'; cx.lineWidth = w; cx.stroke(); cx.strokeStyle = '#c08a4c'; cx.lineWidth = w * .35; cx.beginPath(); cx.moveTo(x0 - w * .2, y0); cx.lineTo(x1 - w * .2, y1); cx.stroke(); };
  wood(x, y, x, top - 8 * s, 4.6 * s);
  const sway = v => Math.sin(t * 2 + v * 2.2) * 4 * s * v, edge = (d, v) => [x + d * W / 2 + sway(v), top + 7 * s + L * v];
  cx.beginPath(); cx.moveTo(...edge(-1, 0)); for (let v = 0; v <= 1.001; v += .1) cx.lineTo(...edge(-1, v)); { const [l, yb] = edge(-1, 1), [r] = edge(1, 1); cx.lineTo(l + W * .02, yb + 20 * s); cx.lineTo((l + r) / 2, yb + 2 * s); cx.lineTo(r - W * .02, yb + 20 * s); } for (let v = 1; v >= -.001; v -= .1) cx.lineTo(...edge(1, v)); cx.closePath();
  cx.fillStyle = a; cx.fill(); cx.save(); cx.clip(); cx.strokeStyle = b; cx.lineWidth = 8 * s; cx.stroke(); // gold edge
  for (let i = 0; i < 4; i++) { const u = x - W / 2 + W * (i + .5) / 4 + Math.sin(t * 2 + i) * 2 * s, q = cx.createLinearGradient(u - 8 * s, 0, u + 8 * s, 0); q.addColorStop(0, '#0000'); q.addColorStop(.5, i % 2 ? '#00000038' : '#ffffff26'); q.addColorStop(1, '#0000'); cx.fillStyle = q; cx.fillRect(u - 8 * s, top, 16 * s, L + 34 * s); } cx.restore();
  cx.strokeStyle = '#1b120a'; cx.lineWidth = 2 * s; cx.stroke(); if (shield) coatAt(x + sway(.5), top + 49 * s, 41 * s);
  wood(x - W * .6, top + 5 * s, x + W * .6, top + 5 * s, 4 * s); for (const [px, py] of [[x, top - 11 * s], [x - W * .64, top + 5 * s], [x + W * .64, top + 5 * s]]) { cx.beginPath(); cx.arc(px, py, 4.4 * s, 0, 7); cx.fillStyle = '#e8b93f'; cx.fill(); cx.strokeStyle = '#3a2410'; cx.lineWidth = 1.6 * s; cx.stroke(); }
  cx.restore();
}
function band(x, y, r) { // a painted border from the book laid round the ground, under the troops
  const [a, b] = KC[g.teams[0].civ], W = 17; cx.save(); const c = (R, w, s) => { cx.beginPath(); cx.arc(x, y, R, 0, 7); cx.lineWidth = w; cx.strokeStyle = s; cx.stroke(); };
  c(r, W + 11, '#1b120a88'); c(r, W + 6, '#d9a93a'); c(r, W + 1.5, '#4a2f10'); c(r, W, a);
  const N = 24; for (let i = 0; i < N; i++) { const an = (i + .5) / N * 2 * Math.PI; cx.save(); cx.translate(x + Math.cos(an) * r, y + Math.sin(an) * r); cx.rotate(an + Math.PI / 2); cx.fillStyle = '#f2cc5b'; if (i % 2) { cx.beginPath(); cx.moveTo(-7, 0); cx.lineTo(0, -6); cx.lineTo(7, 0); cx.lineTo(0, 6); cx.fill(); cx.fillStyle = '#a52019'; cx.beginPath(); cx.arc(0, 0, 2.3, 0, 7); cx.fill(); } else for (const q of [0, 1, 2, 3]) { cx.beginPath(); cx.ellipse(Math.cos(q * Math.PI / 2) * 4.4, Math.sin(q * Math.PI / 2) * 4.4, q % 2 ? 2.3 : 4, q % 2 ? 4 : 2.3, 0, 0, 7); cx.fill(); } cx.restore(); }
  c(r - W / 2 - 1.5, 1.2, '#fff0b8aa'); c(r + W / 2 + 2.6, 1, '#fff0b877'); cx.restore();
}
function crossed(X, Y, s) { // the player's shield on two crossed spears
  for (const d of [-1, 1]) { shade(X - d * 12 * s, Y, 22 * s, 4 * s); cx.lineCap = 'round'; for (const [c, w] of [['#24160a', 4.6], ['#a06c38', 2.4]]) { cx.strokeStyle = c; cx.lineWidth = w * s; cx.beginPath(); cx.moveTo(X - d * 13 * s, Y); cx.lineTo(X + d * 15 * s, Y - 52 * s); cx.stroke(); } cx.save(); cx.translate(X + d * 15 * s, Y - 52 * s); cx.rotate(d * .5); cx.beginPath(); cx.moveTo(0, -15 * s); cx.lineTo(5 * s, -3 * s); cx.lineTo(0, 3 * s); cx.lineTo(-5 * s, -3 * s); cx.closePath(); cx.fillStyle = '#e3e7ea'; cx.fill(); cx.strokeStyle = '#1b120a'; cx.lineWidth = 1.6 * s; cx.stroke(); cx.restore(); }
  coatAt(X, Y - 24 * s, 36 * s);
}
function UNDER(k, home) {
  const b = home === g.teams[0].base, x = home.x, y = home.y;
  if (k === 2) for (const [dx, dy, q] of b ? [[-250, -40, 1.5], [-206, -118, 1.35], [226, -24, 1.4]] : [[-150, -66, 1.5], [-176, 14, 1.6], [176, -62, 1.5]]) prop('tent', x + dx, y + dy, q);
  if (k === 2) { prop('barrel', x + (b ? 196 : 152), y + (b ? -74 : 56), 1.5); prop('fire', x + (b ? -176 : -122), y + (b ? -28 : 62), 1.3); flame(x + (b ? -176 : -122), y + (b ? -33 : 57), 15, 3); }
  if (k === 3) band(x, y, b ? 128 : 112);
}
function seal(x, y, r) { // red wax pressed with the player's arms, hanging from ribbons
  cx.save(); for (const [d, c] of [[-1, '#2b55a8'], [1, '#c8952c']]) { cx.beginPath(); cx.moveTo(x + d * 3, y + r * .6); cx.lineTo(x + d * r * .95, y + r * 1.75); cx.lineTo(x + d * r * .55, y + r * 1.62); cx.lineTo(x + d * r * .3, y + r * 1.95); cx.lineTo(x - d * 4, y + r * .7); cx.closePath(); cx.fillStyle = c; cx.fill(); cx.strokeStyle = '#1b120a'; cx.lineWidth = 2; cx.stroke(); }
  cx.beginPath(); for (let i = 0; i <= 60; i++) { const a = i / 60 * 2 * Math.PI, q = r * (1 + .05 * Math.sin(a * 5 + 1) + .035 * Math.sin(a * 9)); cx.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } cx.closePath(); const q = cx.createRadialGradient(x - r * .4, y - r * .5, 2, x, y, r * 1.1); q.addColorStop(0, '#e4574c'); q.addColorStop(.55, '#b3262a'); q.addColorStop(1, '#6f1112'); cx.fillStyle = q; cx.shadowColor = '#0009'; cx.shadowBlur = 8 * scale; cx.shadowOffsetY = 5 * scale; cx.fill(); cx.shadowColor = '#0000'; cx.strokeStyle = '#3d0808'; cx.lineWidth = 2.4; cx.stroke();
  cx.beginPath(); cx.arc(x, y, r * .76, 0, 7); cx.strokeStyle = '#6f1112'; cx.lineWidth = 3; cx.stroke(); cx.beginPath(); cx.arc(x, y + 1.5, r * .76, .3, 2.8); cx.strokeStyle = '#f08a7a88'; cx.lineWidth = 2; cx.stroke(); coatAt(x, y + 1, r * .98); cx.restore();
}
function MARK(k, home) {
  const b = home === g.teams[0].base, x = home.x, y = home.y;
  if (k === 1) standard(b ? x + 104 : x + 88, b ? y - 84 : y + 8, 1);
  if (k === 2) standard(b ? x + 150 : x + 112, b ? y - 84 : y + 22, .85);
  if (k === 3) ribbon(x, y - (b ? 212 : 172), 'Respawn');
  if (k === 4) { const Y = y - (b ? 236 : 184) + Math.sin(performance.now() / 700) * 3; seal(x, Y, 31); ribbon(x, Y + 27, 'Respawn', 96, 23); }
  if (k === 5) for (const [dx, dy] of b ? [[-142, -66], [142, -66], [-150, 62], [150, 62]] : [[-118, -44], [118, -44], [-118, 72], [118, 72]]) crossed(x + dx, y + dy, 1.15);
}
