type Item = { t: string; d: string; u: string; c: string; tags: string[] };
const form = document.querySelector<HTMLFormElement>('[data-search-form]');
const input = form?.querySelector<HTMLInputElement>('input[name="q"]');
const status = document.querySelector<HTMLElement>('[data-search-status]');
const list = document.querySelector<HTMLElement>('[data-search-results]');
const indexUrl = form?.dataset.index ?? '/search-index.json';
const msgFound = form?.dataset.found ?? '{n} result(s) for “{q}”';
const msgNone = form?.dataset.none ?? 'No results for “{q}”. Try a shorter or different word, or browse by topic below.';
let index: Item[] | null = null;

async function load() {
  if (!index) index = await (await fetch(indexUrl)).json();
  return index!;
}
function score(it: Item, terms: string[]) {
  let total = 0;
  for (const t of terms) {
    let s = 0;
    if (it.t.toLowerCase().includes(t)) s += 5;
    if (it.tags.some((x) => x.toLowerCase().includes(t))) s += 3;
    if (it.c.toLowerCase().includes(t)) s += 2;
    if (it.d.toLowerCase().includes(t)) s += 1;
    if (!s) return 0; // every word must match somewhere
    total += s;
  }
  return total;
}
async function run(q: string) {
  if (!list || !status) return;
  list.replaceChildren();
  const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
  if (!terms.length) { status.textContent = ''; return; }
  const hits = (await load()).map((it) => ({ it, s: score(it, terms) })).filter((x) => x.s > 0).sort((a, b) => b.s - a.s);
  status.textContent = (hits.length ? msgFound : msgNone).replace('{n}', String(hits.length)).replace('{q}', q);
  for (const { it } of hits) {
    const li = document.createElement('li');
    const a = document.createElement('a'); a.href = it.u; a.textContent = it.t;
    const h = document.createElement('h2'); h.append(a);
    const p = document.createElement('p'); p.textContent = it.d;
    const m = document.createElement('span'); m.className = 'cat'; m.textContent = it.c;
    li.append(m, h, p); list.append(li);
  }
}
if (form && input) {
  const q0 = new URLSearchParams(location.search).get('q') ?? '';
  input.value = q0; run(q0);
  let timer: number;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = window.setTimeout(() => { history.replaceState(null, '', input.value ? `?q=${encodeURIComponent(input.value)}` : location.pathname); run(input.value); }, 150);
  });
  form.addEventListener('submit', (e) => { e.preventDefault(); run(input.value); });
}
