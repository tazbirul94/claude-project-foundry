(() => {
  'use strict';
  // Existing reader bookmarks enter the same workspace and preserve anchors.
  const workspace=document.body.dataset.workspace;
  if(workspace&&!new URLSearchParams(location.search).has('standalone')){
    const target=new URL(workspace,location.href);
    target.hash='handbook/'+encodeURIComponent(document.body.dataset.pageRoute)+(location.hash?'?section='+encodeURIComponent(location.hash.slice(1)):'');
    location.replace(target.href);return;
  }

  document.body.classList.add('js-ready');
  const menu = document.getElementById('menu');
  const sidebar = document.getElementById('sidebar');
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open));
    sidebar.dataset.open = String(open);
  });
  const search = document.getElementById('search');
  const results = document.getElementById('search-results');
  const prefix = document.body.dataset.prefix;
  search.addEventListener('input', () => {
    const query = search.value.trim().toLocaleLowerCase();
    results.replaceChildren();
    results.hidden = !query;
    if (!query) return;
    const found = (window.FOUNDRY_SEARCH || []).map(page => ({page,
      score: (page.title.toLocaleLowerCase().includes(query) ? 5 : 0) + (page.text.toLocaleLowerCase().includes(query) ? 1 : 0)
    })).filter(hit => hit.score).sort((a,b) => b.score-a.score || a.page.title.localeCompare(b.page.title)).slice(0,9);
    if (!found.length) {
      const p = document.createElement('p'); p.textContent = 'No guide found. Try a skill name, architecture decision or setup task.'; results.append(p);
    }
    for (const {page} of found) {
      const a = document.createElement('a'); a.href = prefix + page.route;
      a.textContent = page.title;
      const detail = document.createElement('small'); detail.textContent = page.context;
      a.append(detail); results.append(a);
    }
  });
  search.addEventListener('keydown', event => {
    if (event.key === 'Escape') { results.hidden = true; search.blur(); }
    if (event.key === 'ArrowDown' && !results.hidden) { event.preventDefault(); results.querySelector('a')?.focus(); }
  });
  document.addEventListener('keydown', event => {
    if (event.key === '/' && !['INPUT','TEXTAREA'].includes(document.activeElement.tagName)) { event.preventDefault(); search.focus(); }
    if (event.key === 'Escape') { menu.setAttribute('aria-expanded','false'); sidebar.dataset.open='false'; results.hidden=true; }
  });
  document.addEventListener('click', event => { if (!event.target.closest('.search-wrap')) results.hidden=true; });
  const status = document.getElementById('copy-status');
  document.querySelectorAll('.copy').forEach(button => button.addEventListener('click', async () => {
    const text = button.closest('.code-block').querySelector('pre code').textContent;
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(text);
      else {
        const field = document.createElement('textarea'); field.value=text; field.setAttribute('aria-hidden','true');
        field.className='copy-buffer'; document.body.append(field); field.select();
        const copied=document.execCommand('copy'); field.remove(); if (!copied) throw Error('Copy unavailable'); button.focus();
      }
      button.textContent='Copied'; status.textContent='Code copied.';
      setTimeout(() => {button.textContent='Copy';},1600);
    } catch { const range=document.createRange(); range.selectNodeContents(button.closest('.code-block').querySelector('pre code')); const selection=window.getSelection(); selection.removeAllRanges(); selection.addRange(range); status.textContent='Code selected. Press Control or Command plus C to copy it manually.'; button.textContent='Selected'; }
  }));
})();
