// ขอบขวาของเมนูซ้าย: ลากเพื่อปรับความกว้าง ลากจนแคบมากจะพับเมนู ลากออกจากตอนพับจะกางคืน ดับเบิลคลิกกลับค่าเดิม
(() => {
const MIN = 220, MAX = 420, DEF = 268, b = document.body, fold = document.querySelector('#fold');
let w = DEF; try { w = +localStorage.ssw || DEF; } catch (e) {}
const set = v => { w = Math.round(Math.max(MIN, Math.min(MAX, v))); b.style.setProperty('--swo', w + 'px'); h.setAttribute('aria-valuenow', w); try { localStorage.ssw = w; } catch (e) {} };
const h = document.createElement('div'); h.className = 'rz'; h.tabIndex = 0; h.setAttribute('role', 'separator'); h.setAttribute('aria-orientation', 'vertical'); h.setAttribute('aria-label', 'ปรับความกว้างเมนู'); h.setAttribute('aria-valuemin', MIN); h.setAttribute('aria-valuemax', MAX); h.title = 'ลากเพื่อปรับความกว้างเมนู ดับเบิลคลิกเพื่อกลับค่าเดิม'; b.append(h); set(w);
const css = document.createElement('style'); css.textContent = `body{--sw:var(--swo,268px)}body.folded{--sw:80px}
.rz{position:fixed;top:0;bottom:0;left:calc(var(--sw) - 5px);width:10px;z-index:21;cursor:col-resize;touch-action:none;transition:left .28s cubic-bezier(.3,.8,.3,1)}.rz:after{content:"";position:absolute;top:0;bottom:0;left:4px;width:2px;background:var(--brand);opacity:0;transition:opacity .15s}.rz:hover:after,.rz:focus-visible:after,body.rzing .rz:after{opacity:1}.rz:focus-visible{outline:none}
body.rzing,body.rzing *{cursor:col-resize!important;user-select:none!important}body.rzing .side,body.rzing .rz,body.rzing main,body.rzing #app{transition:none!important}
@media(max-width:1000px){.rz{display:none}}body.out .rz{display:none}`; document.head.append(css);
let st = null;
h.onpointerdown = e => { e.preventDefault(); h.setPointerCapture(e.pointerId); st = { x: e.clientX, w: b.classList.contains('folded') ? 80 : w, f: b.classList.contains('folded') }; b.classList.add('rzing'); };
h.onpointermove = e => { if (!st) return; const v = st.w + e.clientX - st.x, f = b.classList.contains('folded');
  if (!f && v < MIN - 70) { fold.click(); return; } if (f && v > 150) { fold.click(); } if (!b.classList.contains('folded')) set(v); };
h.onpointerup = h.onpointercancel = () => { st = null; b.classList.remove('rzing'); };
h.ondblclick = () => { if (b.classList.contains('folded')) fold.click(); set(DEF); };
h.onkeydown = e => { const d = { ArrowLeft: -16, ArrowRight: 16 }[e.key]; if (!d) return; e.preventDefault(); if (b.classList.contains('folded')) { if (d > 0) fold.click(); return; } if (d < 0 && w <= MIN) { fold.click(); return; } set(w + d); };
})();
