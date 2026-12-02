"""Shows which English articles still need translating. Run:  python3 tools/translation_status.py
Workflow: every new post = 1 English file + 1 file per enabled language, same file name:
  src/content/articles/my-post.md          (English)
  src/content/articles/es/my-post.md       (Spanish)  ... pt-br/ fr/ de/ id/ (hi/ ar/ when enabled)"""
import os, re, glob
root = os.path.join(os.path.dirname(__file__), '..')
ui = open(os.path.join(root, 'src/i18n/ui.ts')).read()
langs = [c for c, e in re.findall(r"code: '([a-z-]+)'.*?enabled: (true|false)", ui) if e == 'true' and c != 'en']
art = os.path.join(root, 'src/content/articles')
en = sorted(os.path.basename(f)[:-3] for f in glob.glob(art + '/*.md'))
print(f'{len(en)} English articles\n')
for l in langs:
    have = {os.path.basename(f)[:-3] for f in glob.glob(f'{art}/{l}/*.md')}
    missing = [s for s in en if s not in have]
    print(f'{l:6} {len(have):3} translated, {len(missing):3} missing')
    if '-v' in os.sys.argv: print('       ', ', '.join(missing))
print('\nTip: run with -v to list the missing slugs per language.')
