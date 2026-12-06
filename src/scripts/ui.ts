// Mobile menu, header shadow, reveal-on-scroll. No dependencies.
const header = document.querySelector<HTMLElement>('.site-header');
const btn = document.querySelector<HTMLButtonElement>('[data-menu-btn]');
const links = document.querySelector<HTMLElement>('[data-nav-links]');

btn?.addEventListener('click', () => {
  const open = links?.classList.toggle('open') ?? false;
  btn.setAttribute('aria-expanded', String(open));
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && links?.classList.contains('open')) {
    links.classList.remove('open');
    btn?.setAttribute('aria-expanded', 'false');
    btn?.focus();
  }
});

const onScroll = () => header?.classList.toggle('scrolled', window.scrollY > 8);
onScroll();
window.addEventListener('scroll', onScroll, { passive: true });

const items = document.querySelectorAll<HTMLElement>('[data-reveal]');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver(
    (entries) => entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }),
    { rootMargin: '0px 0px -8% 0px' },
  );
  items.forEach((el) => io.observe(el));
} else {
  items.forEach((el) => el.classList.add('in'));
}

// Language switcher: close when clicking elsewhere or pressing Escape.
document.addEventListener('click', (e) => {
  document.querySelectorAll<HTMLDetailsElement>('details[data-lang][open]').forEach((d) => { if (!d.contains(e.target as Node)) d.open = false; });
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') document.querySelectorAll<HTMLDetailsElement>('details[data-lang][open]').forEach((d) => { d.open = false; });
});

// Theme toggle (the saved choice is applied before first paint in BaseLayout).
document.querySelector<HTMLButtonElement>('[data-theme-toggle]')?.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('theme', next); } catch { /* storage unavailable */ }
});

// Article reading helpers: progress bar, current section in the contents list, copy buttons on code.
const prose = document.querySelector<HTMLElement>('.article-wrap .prose');
if (prose) {
  const bar = document.createElement('div');
  bar.className = 'progress';
  bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  const update = () => {
    const r = prose.getBoundingClientRect();
    const total = r.height - window.innerHeight * 0.6;
    bar.style.transform = `scaleX(${Math.min(1, Math.max(0, -r.top / Math.max(total, 1)))})`;
  };
  update();
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);

  const links = [...document.querySelectorAll<HTMLAnchorElement>('.toc a')];
  const heads = links.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter((h): h is HTMLElement => !!h);
  if (heads.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        links.forEach((a) => a.classList.toggle('active', a.hash === '#' + en.target.id || decodeURIComponent(a.hash.slice(1)) === en.target.id));
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    heads.forEach((h) => io.observe(h));
  }

  const copyIcon = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
  const doneIcon = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>';
  prose.querySelectorAll<HTMLPreElement>('pre').forEach((pre) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'copy-btn';
    b.setAttribute('aria-label', 'Copy code');
    b.innerHTML = copyIcon;
    b.addEventListener('click', () => {
      navigator.clipboard.writeText(pre.innerText.replace(/\n$/, '')).then(() => {
        b.innerHTML = doneIcon;
        setTimeout(() => { b.innerHTML = copyIcon; }, 1600);
      }).catch(() => {});
    });
    pre.appendChild(b);
  });
}
