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
