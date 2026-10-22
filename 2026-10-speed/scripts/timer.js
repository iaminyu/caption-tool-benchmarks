(() => {
  // Times one run: 'file' = a file was chosen (or dropped); 'captions' = the first caption text shows up AFTER that
  // (the detector arms only once the old/demo captions are gone, so a page that already shows them can't fire early).
  const now = () => Math.round(performance.timeOrigin + performance.now());
  if (window.__cg2) { window.__cg2.reset(); return 'reset'; }
  const T = window.__cg2 = { marks: [], clicks: [], armed: false, captionsAt: 0 };
  const save = () => sessionStorage.setItem('__cg2', JSON.stringify({ marks: T.marks, clicks: T.clicks, captionsAt: T.captionsAt }));
  T.mark = (k) => { T.marks.push([k, now()]); save(); };
  T.reset = () => { T.marks = []; T.clicks = []; T.armed = false; T.captionsAt = 0; T.mark('inject'); };
  T.mark('inject');
  const started = () => { T.armed = false; T.captionsAt = 0; };
  document.addEventListener('change', e => { if (e.target && e.target.type === 'file') { started(); T.mark('file'); } }, true);
  document.addEventListener('drop', () => { started(); T.mark('drop'); }, true);
  document.addEventListener('click', e => {
    const el = e.target.closest('button,a,[role=button],label,input') || e.target;
    T.clicks.push([((el.innerText || el.getAttribute('aria-label') || el.tagName) + '').trim().slice(0, 40), now()]); save();
  }, true);
  const re = /expedition\s*59|international space station/i;
  const seen = () => re.test(document.body.innerText) || [...document.querySelectorAll('textarea,input')].some(e => re.test(e.value || ''));
  setInterval(() => {
    if (!T.marks.some(m => m[0] === 'file' || m[0] === 'drop')) return;
    const s = seen();
    if (!T.armed) { if (!s) { T.armed = true; T.mark('armed'); } return; }
    if (!T.captionsAt && s) { T.captionsAt = now(); T.mark('captions'); }
  }, 200);
  return 'ok';
})()
