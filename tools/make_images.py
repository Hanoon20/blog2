"""Generates the article feature images (1200x630 PNG) in the site's palette.
Run:  python3 tools/make_images.py   (needs Pillow + Inter font installed; edit FONT_DIR if needed)
Images are original illustrations, not screenshots."""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S, W, H = 2, 1200, 630
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'images')
FONT_DIR = '/usr/share/fonts/opentype/inter/'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
IV, TXT, GRN, SAGE, MUT, BRD, DARK = '#F8F9F6', '#18211E', '#176B50', '#E5EEE8', '#66716B', '#DDE3DE', '#10231C'
SOFT, LGRN, WARN, WARNS = '#EEF3EF', '#7FD0AC', '#C2553A', '#F6E1DA'

def F(w, size): return ImageFont.truetype(FONT_DIR + f'Inter-{w}.otf', int(size * S))
def M(size): return ImageFont.truetype(MONO, int(size * S))

class C:
    def __init__(s):
        s.im = Image.new('RGB', (W * S, H * S), IV); s.d = ImageDraw.Draw(s.im)
    def sc(s, v): return [int(x * S) for x in v]
    def rr(s, b, r, fill=None, outline=None, w=1):
        s.d.rounded_rectangle(s.sc(b), radius=int(r * S), fill=fill, outline=outline, width=max(1, int(w * S)) if outline else 0)
    def circle(s, cx, cy, r, fill=None, outline=None, w=1):
        s.d.ellipse(s.sc((cx - r, cy - r, cx + r, cy + r)), fill=fill, outline=outline, width=max(1, int(w * S)) if outline else 0)
    def line(s, pts, fill, w=2): s.d.line(s.sc(pts), fill=fill, width=int(w * S), joint='curve')
    def poly(s, pts, fill): s.d.polygon(s.sc(pts), fill=fill)
    def text(s, xy, t, f, fill, anchor='lm'): s.d.text((xy[0] * S, xy[1] * S), t, font=f, fill=fill, anchor=anchor)
    def tw(s, t, f): return s.d.textlength(t, font=f) / S
    def shadow(s, b, r, dy=10, blur=16, alpha=40):
        layer = Image.new('L', s.im.size, 0)
        ImageDraw.Draw(layer).rounded_rectangle(s.sc((b[0], b[1] + dy, b[2], b[3] + dy)), radius=int(r * S), fill=alpha)
        layer = layer.filter(ImageFilter.GaussianBlur(blur * S))
        s.im.paste(Image.new('RGB', s.im.size, (16, 35, 28)), (0, 0), layer)
        s.d = ImageDraw.Draw(s.im)
    def card(s, b, r=14, fill='#FFFFFF'):
        s.shadow(b, r); s.rr(b, r, fill=fill, outline=BRD, w=1.2)
    def window(s, b, title=''):
        s.card(b); x, y = b[0], b[1]
        for i in range(3): s.circle(x + 22 + i * 17, y + 20, 5, fill=BRD)
        if title: s.text((x + 90, y + 20), title, F('SemiBold', 15), MUT)
        s.line((x, y + 40, b[2], y + 40), BRD, 1.2)
    def pill(s, x, y, t, f, fill, fg, padx=18, h=34, dot=None, right=False):
        w = s.tw(t, f) + padx * 2 + (18 if dot else 0)
        if right: x = x - w
        s.rr((x, y, x + w, y + h), h / 2, fill=fill, outline=BRD if fill == '#FFFFFF' else None, w=1.2)
        tx = x + padx
        if dot: s.circle(x + padx + 4, y + h / 2, 5, fill=dot); tx += 18
        s.text((tx, y + h / 2), t, f, fg); return w
    def tracked(s, xy, t, f, fill, tr=2.2):
        x = xy[0]
        for ch in t: s.text((x, xy[1]), ch, f, fill); x += s.tw(ch, f) + tr
        return x - xy[0]
    def arrow(s, x1, y1, x2, y2, color=GRN, w=3, head=11, dashed=False):
        if dashed:
            L = math.hypot(x2 - x1, y2 - y1); n = int(L // 14)
            for i in range(0, n, 2):
                a, b = i / n, min(1, (i + 1) / n)
                s.line((x1 + (x2 - x1) * a, y1 + (y2 - y1) * a, x1 + (x2 - x1) * b, y1 + (y2 - y1) * b), color, w)
        else: s.line((x1, y1, x2, y2), color, w)
        a = math.atan2(y2 - y1, x2 - x1)
        s.poly((x2, y2, x2 - head * math.cos(a - .45), y2 - head * math.sin(a - .45), x2 - head * math.cos(a + .45), y2 - head * math.sin(a + .45)), color)
    def check(s, cx, cy, r, w=4, col='#FFFFFF'):
        s.line((cx - r * .45, cy + r * .02, cx - r * .1, cy + r * .38, cx + r * .5, cy - r * .35), col, w)
    def bg(s, a=(1130, 610), b=(40, 10)):
        s.circle(a[0], a[1], 330, fill=SAGE); s.circle(b[0], b[1], 170, fill=SOFT)
    def chip(s, t):
        f = F('ExtraBold', 14); w = s.tracked((-999, -999), t, f, GRN) + 50
        s.rr((60, 46, 60 + w, 82), 18, fill='#FFFFFF', outline=BRD, w=1.2); s.circle(80, 64, 5, fill=GRN)
        s.tracked((94, 64), t, f, GRN)
    def save(s, name):
        im = s.im.resize((W, H), Image.LANCZOS); im.save(os.path.join(OUT, name), optimize=True)

def sheet(c, x, y, colw, headers, rows, hl=(), rowh=40, title='', num=(), fs=18):
    w = sum(colw); h = 40 + rowh * (len(rows) + 1) + 14
    c.window((x, y, x + w, y + h), title)
    hy = y + 40; c.rr((x + 1, hy + 1, x + w - 1, hy + rowh), 0, fill=SOFT)
    xs = [x + sum(colw[:i]) for i in range(len(colw))]
    for i, t in enumerate(headers):
        if i in num: c.text((xs[i] + colw[i] - 18, hy + rowh / 2), t, F('Bold', fs - 3), MUT, 'rm')
        else: c.text((xs[i] + 18, hy + rowh / 2), t, F('Bold', fs - 3), MUT)
    for r, row in enumerate(rows):
        ry = hy + rowh * (r + 1)
        if r in hl:
            c.rr((x + 1, ry, x + w - 1, ry + rowh), 0, fill=SAGE); c.rr((x + 1, ry, x + 6, ry + rowh), 0, fill=GRN)
        c.line((x, ry, x + w, ry), BRD, 1)
        for i, cell in enumerate(row):
            cy = ry + rowh / 2
            if isinstance(cell, tuple):
                kind = cell[1]; f = F('Bold', fs - 4)
                tx = c.tw(cell[0], f) + 28
                c.rr((xs[i] + 18, cy - 15, xs[i] + 18 + tx, cy + 15), 15, fill=WARNS if kind == 'warn' else SAGE)
                c.text((xs[i] + 32, cy), cell[0], f, WARN if kind == 'warn' else GRN); continue
            f = F('SemiBold' if r in hl else 'Medium', fs); col = TXT
            if i in num: c.text((xs[i] + colw[i] - 18, cy), str(cell), f, col, 'rm')
            else: c.text((xs[i] + 18, cy), str(cell), f, col)
    return (x, y, x + w, y + h)

def code_pill(c, right, y, t, size=21):
    f = M(size); w = c.tw(t, f) + 48; x = right - w
    c.shadow((x, y, right, y + 56), 14, dy=6, blur=10, alpha=45)
    c.rr((x, y, right, y + 56), 14, fill=DARK); c.text((x + 24, y + 28), t, f, '#EAF1EC')
    return x

# ---------------- scenes ----------------
def qry():
    c = C(); c.bg(); c.chip('GOOGLE SHEETS')
    rows = [('01-05', 'Laptop', 'North', 1200), ('01-12', 'Monitor', 'South', 300), ('01-20', 'Laptop', 'South', 900), ('02-03', 'Keyboard', 'North', 80),
            ('02-14', 'Monitor', 'North', 320), ('02-21', 'Laptop', 'North', 1000), ('03-02', 'Keyboard', 'South', 90), ('03-15', 'Monitor', 'South', 280)]
    sheet(c, 60, 122, [120, 170, 140, 120], ['Date', 'Product', 'Region', 'Sales'], rows, hl=(0, 3, 4, 5), title='Sales data', num=(3,))
    code_pill(c, 1140, 40, "=QUERY(A1:D9, \"select * where C = 'North'\", 1)", 20)
    res = [('Laptop', 'North', 1200), ('Keyboard', 'North', 80), ('Monitor', 'North', 320), ('Laptop', 'North', 1000)]
    sheet(c, 770, 215, [140, 120, 110], ['Product', 'Region', 'Sales'], res, title='Result', num=(2,))
    c.arrow(624, 335, 758, 335)
    c.save('how-to-use-query-function.png')

def sumifs():
    c = C(); c.bg(a=(90, 620), b=(1160, 20)); c.chip('EXCEL')
    rows = [('North', 'Laptop', 'Asha', 1200), ('South', 'Laptop', 'Ben', 900), ('North', 'Monitor', 'Asha', 300), ('East', 'Laptop', 'Chen', 1100),
            ('North', 'Laptop', 'Dev', 1000), ('South', 'Monitor', 'Ben', 250), ('East', 'Monitor', 'Chen', 400), ('North', 'Monitor', 'Dev', 350)]
    sheet(c, 600, 122, [120, 130, 150, 140], ['Region', 'Product', 'Salesperson', 'Amount'], rows, hl=(0, 2, 4, 7), title='Sales', num=(3,))
    c.pill(60, 130, 'Region = North', F('SemiBold', 19), '#FFFFFF', TXT, h=42, dot=GRN)
    c.arrow(130, 178, 130, 232)
    c.shadow((60, 240, 400, 440), 18); c.rr((60, 240, 400, 440), 18, fill=DARK)
    c.tracked((90, 280), 'SUMIFS TOTAL', F('Bold', 15), LGRN)
    c.text((90, 352), 'Σ', F('ExtraBold', 76), LGRN); c.text((160, 352), '2850', F('ExtraBold', 84), '#FFFFFF')
    c.text((90, 405), 'North rows added: 1200 + 300 + 1000 + 350', F('Medium', 14), '#9FB5AA')
    c.arrow(588, 400, 412, 400)
    code_pill(c, 560, 490, '=SUMIFS(D2:D9, A2:A9, "North")', 19)
    c.save('excel-sumifs-tutorial.png')

def dash():
    c = C(); c.bg(); c.chip('DASHBOARDS')
    c.window((60, 100, 1140, 585), 'Dashboard')
    f = F('SemiBold', 15); w = c.tw('Product: All', f) + 52; x0 = 1110 - w
    c.rr((x0, 108, 1110, 134), 13, fill=SOFT); c.text((x0 + 16, 121), 'Product: All', f, TXT)
    c.poly((1110 - 28, 118, 1110 - 14, 118, 1110 - 21, 126), TXT)
    for i, lab in enumerate(['Total sales', 'Orders', 'Average order']):
        x = 90 + i * 350
        c.rr((x, 155, x + 320, 265), 12, fill='#F4F7F4', outline=BRD, w=1.2)
        c.text((x + 22, 185), lab, F('SemiBold', 17), MUT)
        c.rr((x + 22, 212, x + 22 + [150, 96, 128][i], 242), 8, fill=DARK)
        c.rr((x + 250, 205, x + 298, 235), 15, fill=SAGE); c.text((x + 274, 220), '▲', F('Bold', 12), GRN, 'mm')
    c.rr((90, 290, 650, 560), 12, outline=BRD, w=1.2); c.text((112, 316), 'Monthly sales', F('Bold', 18), TXT)
    hs = [60, 72, 66, 92, 84, 112, 102, 130, 122, 148, 140, 172]; pts = []
    for i, h in enumerate(hs):
        x = 112 + i * 42; c.rr((x, 540 - h, x + 28, 540), 5, fill=GRN if i >= 9 else '#B7D5C7'); pts += [x + 14, 540 - h - 14]
    c.line(pts, TXT, 2.5)
    for i in range(0, len(pts), 2): c.circle(pts[i], pts[i + 1], 4.5, fill='#FFFFFF', outline=TXT, w=2)
    c.rr((680, 290, 1110, 560), 12, outline=BRD, w=1.2); c.text((702, 316), 'Top products', F('Bold', 18), TXT)
    for i, L in enumerate([280, 232, 176, 128, 84]):
        y = 352 + i * 40; c.rr((702, y, 770, y + 22), 8, fill=SOFT); c.rr((784, y, 784 + L, y + 22), 8, fill=GRN if i == 0 else '#B7D5C7')
    c.save('build-simple-business-dashboard-google-sheets.png')

def script():
    c = C(); c.bg(a=(1140, 40), b=(60, 640)); c.chip('AUTOMATION')
    # sheet card
    c.window((70, 170, 380, 440))
    for r in range(5):
        y = 210 + r * 44
        if r == 0: c.rr((71, y, 379, y + 44), 0, fill=SOFT)
        if r == 3: c.rr((71, y, 379, y + 44), 0, fill=WARNS); c.rr((71, y, 77, y + 44), 0, fill=WARN)
        if r: c.line((70, y, 380, y), BRD, 1)
        for i, wd in enumerate([70, 40, 40]):
            c.rr((96 + [0, 108, 190][i], y + 16, 96 + [0, 108, 190][i] + wd, y + 28), 6, fill=(WARN if (r == 3 and i == 1) else (MUT if r == 0 else BRD)))
    c.text((225, 468), 'Inventory sheet', F('SemiBold', 17), MUT, 'mm')
    # clock
    c.arrow(392, 320, 468, 320, dashed=True)
    c.circle(430, 262, 22, fill='#FFFFFF', outline=GRN, w=2.5); c.line((430, 262, 430, 248), GRN, 3); c.line((430, 262, 441, 268), GRN, 3)
    c.text((430, 306), 'daily', F('Bold', 14), GRN, 'mm')
    # script card
    c.shadow((480, 150, 820, 460), 16); c.rr((480, 150, 820, 460), 16, fill=DARK)
    for i in range(3): c.circle(504 + i * 17, 176, 5, fill='#3a5a4c')
    f = M(19); y = 232
    def seg(x, y, parts):
        for t, col in parts: c.text((x, y), t, f, col); x += c.tw(t, f)
    seg(508, y, [('function ', LGRN), ('sendAlert', '#FFFFFF'), ('() {', '#9FB5AA')])
    seg(530, y + 38, [('if ', LGRN), ('(stock <= reorder)', '#EAF1EC')])
    seg(552, y + 76, [('MailApp', '#F2C879'), ('.sendEmail(', '#EAF1EC')])
    seg(574, y + 114, [('list', '#EAF1EC'), (');', '#9FB5AA')])
    seg(508, y + 152, [('}', '#9FB5AA')])
    c.text((650, 492), 'Apps Script', F('SemiBold', 17), MUT, 'mm')
    c.arrow(832, 320, 902, 320, dashed=True)
    # mail card
    c.card((910, 195, 1140, 425))
    c.circle(948, 238, 20, fill=GRN); c.text((948, 238), '!', F('ExtraBold', 22), '#FFFFFF', 'mm')
    c.rr((982, 226, 1096, 238), 6, fill=BRD); c.rr((982, 244, 1056, 254), 5, fill=SOFT)
    c.text((934, 296), 'Low stock alert', F('Bold', 21), TXT)
    for i, wd in enumerate([170, 150, 110]): c.rr((934, 326 + i * 26, 934 + wd, 336 + i * 26), 5, fill=BRD)
    c.circle(1128, 197, 15, fill=WARN); c.text((1128, 197), '1', F('Bold', 16), '#FFFFFF', 'mm')
    c.text((1025, 468), 'Your inbox', F('SemiBold', 17), MUT, 'mm')
    c.save('google-apps-script-email-notifications.png')

def ai():
    c = C(); c.bg(); c.chip('AI WORKFLOWS')
    c.window((60, 110, 690, 545), 'Assistant')
    c.rr((240, 165, 660, 225), 16, fill=SAGE); c.text((262, 195), 'Total amount by region and date range?', F('Medium', 19), TXT)
    c.circle(96, 290, 19, fill=GRN)
    cx, cy = 96, 290; pts = []
    for i in range(8):
        a = i * math.pi / 4 - math.pi / 2; r = 11 if i % 2 == 0 else 3.5; pts += [cx + r * math.cos(a), cy + r * math.sin(a)]
    c.poly(pts, '#FFFFFF')
    c.rr((132, 258, 660, 415), 16, fill=SOFT, outline=BRD, w=1.2); c.text((154, 283), 'Try this formula:', F('SemiBold', 17), MUT)
    c.rr((152, 305, 640, 392), 10, fill=DARK)
    c.text((172, 331), '=SUMIFS(C2:C, B2:B, F1,', M(18), '#EAF1EC'); c.text((172, 364), '  A2:A, ">="&G1, A2:A, "<="&H1)', M(18), LGRN)
    x = 132
    for t in ['Test on sample rows', 'Check edge cases']:
        f = F('SemiBold', 16); w = c.tw(t, f) + 64
        c.rr((x, 440, x + w, 478), 19, fill='#FFFFFF', outline=BRD, w=1.2)
        c.circle(x + 24, 459, 9, fill=GRN); c.check(x + 24, 459, 18, 2.2)
        c.text((x + 44, 459), t, f, TXT); x += w + 24
    c.arrow(700, 330, 744, 330)
    c.window((756, 180, 1140, 440), 'Your sheet')
    for r in range(5):
        y = 226 + r * 40
        if r: c.line((756, y, 1140, y), BRD, 1)
        for i, wd in enumerate([70, 90, 60]): c.rr((782 + [0, 110, 230][i], y + 14, 782 + [0, 110, 230][i] + wd, y + 25), 5, fill=BRD if r else MUT)
    c.rr((957, 386, 1124, 426), 8, fill=SAGE, outline=GRN, w=2); c.text((1040, 406), 'result', F('Bold', 17), GRN, 'mm')
    c.circle(1112, 178, 32, fill=GRN); c.check(1112, 178, 54, 5)
    c.pill(756, 462, 'Matches a hand calculation', F('SemiBold', 16), '#FFFFFF', TXT, h=38, padx=16, dot=GRN)
    c.save('use-ai-to-write-spreadsheet-formulas.png')

def inv():
    c = C(); c.bg(a=(1150, 600), b=(30, 20)); c.chip('FREE TEMPLATES')
    rows = [('Printer paper', 42, 20, ('OK', 'ok')), ('Pens', 18, 25, ('Reorder', 'warn')), ('Toner', 3, 2, ('OK', 'ok')),
            ('Stapler', 8, 5, ('OK', 'ok')), ('Notebooks', 6, 10, ('Reorder', 'warn')), ('USB cables', 30, 12, ('OK', 'ok'))]
    sheet(c, 60, 118, [230, 130, 140, 150], ['Item', 'On hand', 'Reorder at', 'Status'], rows, title='Inventory', num=(1, 2))
    c.shadow((770, 118, 1140, 280), 18); c.rr((770, 118, 1140, 280), 18, fill=DARK)
    c.tracked((800, 152), 'ITEMS TO REORDER', F('Bold', 14), LGRN); c.text((800, 224), '2', F('ExtraBold', 84), '#FFFFFF')
    c.rr((880, 196, 1108, 214), 9, fill='#1d3a2f'); c.rr((880, 196, 880 + 76, 214), 9, fill=WARN)
    c.card((770, 304, 1140, 462), 18)
    c.tracked((800, 338), 'PRODUCTS TRACKED', F('Bold', 14), MUT); c.text((800, 408), '6', F('ExtraBold', 84), TXT)
    c.rr((880, 380, 1108, 398), 9, fill=SAGE); c.rr((880, 380, 1108, 398), 9, fill=GRN)
    code_pill(c, 710, 496, '=IF(G2<=H2, "Reorder", "OK")', 19)
    c.save('google-sheets-inventory-template.png')

def og():
    c = C(); c.bg(a=(1150, 620), b=(40, 20))
    f = F('ExtraBold', 56)
    c.tracked((70, 120), 'SPREADSHEETS · DASHBOARDS · AUTOMATION', F('ExtraBold', 15), GRN)
    for i, t in enumerate(['Smarter Spreadsheets.', 'Better Workflows.', 'Less Busywork.']): c.text((70, 220 + i * 76), t, f, TXT if i < 2 else GRN)
    c.text((70, 480), 'Practical Excel, Google Sheets and automation guides.', F('Medium', 22), MUT)
    c.window((770, 120, 1150, 500), 'Dashboard')
    for i in range(3):
        x = 794 + i * 118; c.rr((x, 168, x + 106, 230), 8, fill='#F4F7F4', outline=BRD, w=1.2); c.rr((x + 12, 182, x + 52, 190), 4, fill=BRD); c.rr((x + 12, 202, x + 70, 218), 5, fill=DARK)
    hs = [40, 56, 50, 74, 66, 92]; pts = []
    for i, h in enumerate(hs):
        x = 800 + i * 52; c.rr((x, 456 - h, x + 36, 456), 5, fill=GRN if i == 5 else '#B7D5C7'); pts += [x + 18, 456 - h - 12]
    c.line(pts, TXT, 2.5)
    c.rr((1100, 252, 1118, 456), 0, fill=None)
    c.save('og-default.png')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn in (qry, sumifs, dash, script, ai, inv, og): fn(); print('made', fn.__name__)
