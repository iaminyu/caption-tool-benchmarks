(() => {
  // One script for every tool: blocks native file/save pickers, logs file choice + clicks, and logs every change of
  // "busy" text (uploading / processing / N% …), caption text and "done" text with a timestamp.
  const now = () => Math.round(performance.timeOrigin + performance.now());
  if (window.__w) return 'already';
  const orig = HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click = function () {
    if (this.type === 'file') { this.setAttribute('data-cg-file', '1'); this.setAttribute('aria-label', 'cg-target-file'); if (!this.isConnected) { this.style.display = 'none'; document.body.appendChild(this); } return; }
    return orig.call(this);
  };
  if (HTMLInputElement.prototype.showPicker) { const sp = HTMLInputElement.prototype.showPicker; HTMLInputElement.prototype.showPicker = function () { if (this.type === 'file') { this.setAttribute('data-cg-file', '1'); this.setAttribute('aria-label', 'cg-target-file'); return; } return sp.call(this); }; }
  window.showOpenFilePicker = undefined; window.showSaveFilePicker = undefined;
  const W = window.__w = { ev: [], clicks: [], st: {} };
  const save = () => { try { sessionStorage.setItem('__w', JSON.stringify({ ev: W.ev, clicks: W.clicks })); } catch (e) {} };
  W.ev.push(['inject', now()]);
  document.addEventListener('change', e => { if (e.target && e.target.type === 'file') { W.ev.push(['file', now()]); save(); } }, true);
  document.addEventListener('click', e => { const el = e.target.closest('button,a,[role=button],label,input') || e.target; W.clicks.push([((el.innerText || el.getAttribute('aria-label') || el.tagName) + '').trim().replace(/\s+/g, ' ').slice(0, 40), now()]); save(); }, true);
  const CAP = /expedition\s*59|international space station/i;
  const BUSY = /[^\n]{0,40}(uploading|processing|generating|transcribing|exporting|rendering|preparing|analy[sz]ing|step \d of \d|\b\d{1,3}\s?%)[^\n]{0,30}/i;
  const DONE = /[^\n]{0,30}(exported|export complete|download ready|ready to download|your video is ready)[^\n]{0,30}/i;
  setInterval(() => {
    const t = document.body.innerText + '\n' + [...document.querySelectorAll('textarea,input')].map(e => e.value || '').join('\n');
    const cap = CAP.test(t);
    if (cap !== !!W.st.cap) { W.st.cap = cap; W.ev.push([cap ? 'cap+' : 'cap-', now()]); save(); }
    const b = (t.match(BUSY) || [''])[0].trim().slice(0, 60);
    if (b !== (W.st.busy || '')) { W.st.busy = b; W.ev.push(['busy:' + b, now()]); if (W.ev.length > 400) W.ev.splice(1, 100); save(); }
    const d = (t.match(DONE) || [''])[0].trim().slice(0, 60);
    if (d !== (W.st.done || '')) { W.st.done = d; W.ev.push(['done:' + d, now()]); save(); }
  }, 150);
  return 'ok';
})()
