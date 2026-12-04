// cinema mode: pressing play fades the page to dark, folds the left menu and widens the video; a click outside the video brings everything back
(() => {
  const b = document.body, H = document.documentElement; let on = 0, prev = null, t;
  const css = document.createElement('style'); css.textContent = `
html.thm *,html.thm *:before,html.thm *:after{transition:background-color .9s ease,color .9s ease,border-color .9s ease,fill .9s ease,stroke .9s ease,box-shadow .9s ease,margin-left .45s cubic-bezier(.3,.8,.3,1),left .45s cubic-bezier(.3,.8,.3,1),max-width .6s cubic-bezier(.3,.8,.3,1),grid-template-columns .6s cubic-bezier(.3,.8,.3,1)!important}
.scene .in:has(.watch),.watch{transition:max-width .6s cubic-bezier(.3,.8,.3,1),grid-template-columns .6s cubic-bezier(.3,.8,.3,1)}
@media(min-width:1001px){body.cine .scene .in{max-width:min(1680px,100%)}body.cine .watch{grid-template-columns:minmax(0,3.2fr) minmax(260px,.9fr)}}
@media(prefers-reduced-motion:reduce){html.thm *,html.thm *:before,html.thm *:after{transition-duration:.01s!important}}`;
  document.head.append(css);
  const fade = f => { H.classList.add('thm'); requestAnimationFrame(() => { f(); clearTimeout(t); t = setTimeout(() => H.classList.remove('thm'), 1000); }); };
  const enter = () => { if (on || !window.ssTheme) return; on = 1; prev = { d: ssTheme.get(), f: b.classList.contains('folded') }; fade(() => { if (!prev.d) ssTheme.set(true); b.classList.add('folded', 'cine'); }); };
  const exit = () => { if (!on) return; on = 0; fade(() => { if (!prev.d && ssTheme.get()) ssTheme.set(false); if (!prev.f) b.classList.remove('folded'); b.classList.remove('cine'); }); };
  document.addEventListener('play', e => { if (e.target.id == 'v') enter(); }, true);
  document.addEventListener('pointerdown', e => { if (on && !e.target.closest('.pl')) exit(); }, true);
  addEventListener('keydown', e => { if (e.key == 'Escape' && !document.fullscreenElement) exit(); });
  addEventListener('hashchange', () => { if (!location.hash.startsWith('#/watch/')) exit(); });
  window.ssCine = { enter, exit, get on() { return !!on; } };
})();
