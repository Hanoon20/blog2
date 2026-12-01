"""Third batch: bold 'cover' style images with a big title. Run: python3 tools/make_images3.py"""
from make_images2 import *

def cover(c, chip, lines, size=58, sub=None, pillt=None):
    c.chip(chip); lh = size * 1.12; extra = (46 if sub else 0) + (58 if pillt else 0)
    y0 = 330 - (len(lines) * lh + extra) / 2 + lh / 2
    for i, t in enumerate(lines): c.text((60, y0 + i * lh), t, F('ExtraBold', size), GRN if i == len(lines) - 1 else TXT)
    y = y0 + len(lines) * lh - lh / 2 + 24
    if sub: c.text((60, y), sub, F('Medium', 21), MUT); y += 40
    if pillt: c.pill(60, y + 8, pillt, F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)

def gsb():
    c = C(); c.bg(); cover(c, 'GOOGLE SHEETS', ['Google Sheets', 'for', 'Beginners'], 62, 'A step-by-step tutorial')
    c.rr((610, 124, 1130, 170), 12, fill='#FFFFFF', outline=BRD, w=1.2); c.text((632, 147), 'fx', F('Bold', 18), GRN); c.text((676, 147), '=SUM(B2:C2)', M(20), TXT)
    sheet(c, 610, 190, [140, 120, 120, 140], ['Name', 'Maths', 'Science', 'Total'], [('Asha', 78, 85, 163), ('Ben', 64, 72, 136), ('Chen', 91, 88, 179)], hl=(0,), title='Class marks', num=(1, 2, 3))
    x = 610
    for t in ['SUM', 'AVERAGE', 'MAX', 'ROUND']: x += chipcell(c, x, 440, t, '#FFFFFF', GRN, M(15)) + 12
    c.save('google-sheets-for-beginners-tutorial.png')

def xb():
    c = C(); c.bg(a=(1130, 80), b=(60, 640)); cover(c, 'EXCEL', ['12 Excel', 'Formulas Every', 'New Employee', 'Should Know'], 52, None, 'With examples you can check')
    for x, y, f, res, lab in [(650, 128, '=SUM(D2:D4)', '47.25', 'SUM'), (590, 262, '=AVERAGE(D2:D4)', '15.75', 'AVERAGE'), (650, 396, '=IF(D2>=16,"Big","Small")', 'Small', 'IF')]:
        b = (x, y, x + 490, y + 112); c.card(b, 16)
        c.pill(x + 24, y + 18, lab, F('ExtraBold', 13), SOFT, GRN, h=26, padx=12)
        c.text((x + 24, y + 70), f, M(19 if len(f) > 20 else 20), TXT)
        c.rr((x + 340, y + 22, x + 466, y + 90), 14, fill=DARK); c.text((x + 403, y + 56), res, F('ExtraBold', 28), '#FFFFFF', 'mm')
    c.save('excel-basic-formulas-for-beginners.png')

def bud():
    c = C(); c.bg(a=(90, 620), b=(1160, 20)); cover(c, 'DASHBOARDS', ['Personal', 'Budget', 'Dashboard'], 62, 'In Google Sheets, step by step')
    c.window((600, 100, 1140, 560), 'Budget')
    for i, (lab, val, dk) in enumerate([('Income', '800', False), ('Spent', '375', False), ('Saved', '425', True)]):
        x = 620 + i * 172; c.rr((x, 150, x + 160, 236), 12, fill=DARK if dk else '#F4F7F4', outline=None if dk else BRD, w=1.2)
        c.text((x + 16, 176), lab, F('SemiBold', 15), LGRN if dk else MUT); c.text((x + 16, 213), val, F('ExtraBold', 34), '#FFFFFF' if dk else TXT)
    cx, cy, R = 720, 390, 85; ang = -90; cols = [GRN, '#4C9E7F', '#8CC7AF', '#B7D5C7', '#DDE9E2']
    for v, col in zip([180, 70, 60, 45, 20], cols):
        d = v / 375 * 360; c.d.pieslice(c.sc((cx - R, cy - R, cx + R, cy + R)), ang, ang + d, fill=col); ang += d
    c.circle(cx, cy, 50, fill='#FFFFFF'); c.text((cx, cy - 8), '53%', F('ExtraBold', 26), TXT, 'mm'); c.text((cx, cy + 16), 'saved', F('Medium', 14), MUT, 'mm')
    for i, (n, col) in enumerate(zip(['Food', 'Fun', 'Transport', 'Books', 'Phone'], cols)):
        y = 318 + i * 40; c.circle(850, y, 7, fill=col); c.text((870, y), n, F('SemiBold', 18), TXT)
        c.rr((990, y - 6, 990 + [110, 44, 38, 28, 12][i], y + 6), 6, fill=col)
    c.save('student-budget-dashboard-google-sheets.png')

def forms():
    c = C(); c.bg(a=(1100, 620), b=(40, 10)); cover(c, 'AUTOMATION', ['Forms to Sheets', 'on Autopilot'], 50, 'Auto-save answers and email alerts')
    W3 = 165
    x1, x2, x3 = 545, 755, 965
    c.card((x1, 190, x1 + W3, 450), 14); c.rr((x1, 190, x1 + W3, 226), 14, fill=GRN); c.rr((x1, 212, x1 + W3, 226), 0, fill=GRN)
    c.rr((x1 + 16, 198, x1 + 100, 210), 6, fill='#FFFFFF')
    for i in range(3): y = 248 + i * 54; c.rr((x1 + 16, y, x1 + 90, y + 9), 4, fill=BRD); c.rr((x1 + 16, y + 16, x1 + W3 - 16, y + 38), 6, outline=BRD, w=1.2)
    c.rr((x1 + 16, 412, x1 + 96, 436), 12, fill=GRN)
    c.arrow(x1 + W3 + 6, 320, x2 - 8, 320, w=3, dashed=True)
    c.window((x2, 190, x2 + W3, 450))
    for r in range(5):
        y = 236 + r * 40
        if r == 4: c.rr((x2 + 1, y, x2 + W3 - 1, y + 40), 0, fill=SAGE); c.rr((x2 + 1, y, x2 + 6, y + 40), 0, fill=GRN)
        elif r: c.line((x2, y, x2 + W3, y), BRD, 1)
        for i, wd in enumerate([40, 50, 30]): c.rr((x2 + 18 + [0, 48, 106][i], y + 15, x2 + 18 + [0, 48, 106][i] + wd * .8, y + 25), 5, fill=GRN if (r == 4 and i == 0) else BRD)
    c.arrow(x2 + W3 + 6, 320, x3 - 8, 320, w=3, dashed=True)
    c.card((x3, 215, x3 + W3, 425), 14); c.circle(x3 + 36, 258, 17, fill=GRN); c.text((x3 + 36, 258), '!', F('ExtraBold', 20), '#FFFFFF', 'mm')
    c.rr((x3 + 64, 249, x3 + W3 - 16, 259), 5, fill=BRD); c.text((x3 + 16, 312), 'New response', F('Bold', 16), TXT)
    for i, wd in enumerate([130, 110, 80]): c.rr((x3 + 16, 340 + i * 24, x3 + 16 + wd, 350 + i * 24), 5, fill=BRD)
    c.circle(x3 + W3 - 6, 217, 14, fill=WARN); c.text((x3 + W3 - 6, 217), '1', F('Bold', 15), '#FFFFFF', 'mm')
    for x, t in [(x1, 'Form'), (x2, 'Sheet'), (x3, 'Email')]: c.text((x + W3 / 2, 480), t, F('SemiBold', 17), MUT, 'mm')
    c.save('google-forms-to-google-sheets-automation.png')

def ai10():
    c = C(); c.bg(); cover(c, 'AI WORKFLOWS', ['10 Ways to', 'Use AI with', 'Spreadsheets'], 58, 'For students and office workers')
    labs = ['Explain formulas', 'Write formulas', 'Debug errors', 'Clean data', 'Practice data', 'Plan layouts', 'Summarise', 'Draft scripts', 'Convert apps', 'Quiz yourself']
    for i, t in enumerate(labs):
        col, row = i % 2, i // 2; x = 590 + col * 280; y = 140 + row * 74
        c.shadow((x, y, x + 262, y + 58), 14, dy=5, blur=8, alpha=26); c.rr((x, y, x + 262, y + 58), 14, fill=DARK if i in (0, 5) else '#FFFFFF', outline=None if i in (0, 5) else BRD, w=1.2)
        c.circle(x + 30, y + 29, 16, fill=LGRN if i in (0, 5) else GRN); c.text((x + 30, y + 29), str(i + 1), F('ExtraBold', 16), DARK if i in (0, 5) else '#FFFFFF', 'mm')
        c.text((x + 58, y + 29), t, F('SemiBold', 18), '#FFFFFF' if i in (0, 5) else TXT)
    c.circle(1108, 96, 32, fill=GRN); sparkle(c, 1108, 96, 17)
    c.save('ai-for-spreadsheets-10-ways.png')

def planner():
    c = C(); c.bg(a=(1100, 620), b=(40, 10)); cover(c, 'FREE TEMPLATES', ['Weekly Planner', 'Template'], 54, 'For students and workers', 'Free .xlsx download')
    c.window((600, 100, 1140, 540), 'Planner'); days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    c.rr((601, 141, 1139, 183), 0, fill=SOFT)
    for i, d in enumerate(days): c.text((702 + i * 88, 162), d, F('Bold', 15), MUT, 'mm')
    AC = {'Class': ('#F9E8C2', '#8A6410'), 'Study': ('#DCEBE3', GRN), 'Exercise': (WARNS, WARN), 'Meals': ('#EEF3EF', MUT), 'Rest': ('#E8E2F3', '#5B4A8A')}
    plan = [('06:00', ['Exercise', 'Exercise', None, 'Exercise', 'Exercise']), ('07:00', ['Meals'] * 5), ('08:00', ['Class'] * 5), ('09:00', ['Class', 'Class', 'Class', 'Class', 'Study']),
            ('10:00', ['Class', 'Study', 'Class', 'Class', 'Study']), ('13:00', ['Study', 'Study', 'Study', 'Study', 'Rest']), ('14:00', ['Study', 'Study', 'Study', 'Study', None]), ('16:00', ['Rest'] * 5)]
    for r, (t, cells) in enumerate(plan):
        y = 189 + r * 40; c.text((616, y + 17), t, F('SemiBold', 13), MUT)
        for i, a in enumerate(cells):
            x = 660 + i * 88
            if a: bg_, fg = AC[a]; c.rr((x, y, x + 82, y + 34), 8, fill=bg_); c.text((x + 41, y + 17), a, F('Bold', 13), fg, 'mm')
            else: c.rr((x, y, x + 82, y + 34), 8, outline=BRD, w=1)
    x = 616
    for a in ['Class', 'Study', 'Exercise', 'Rest']:
        bg_, fg = AC[a]; c.rr((x, 517, x + 12, 529), 3, fill=bg_, outline=fg, w=1); c.text((x + 18, 523), a, F('SemiBold', 12), MUT); x += 20 + c.tw(a, F('SemiBold', 12)) + 16
    c.save('weekly-planner-template-excel-google-sheets.png')

if __name__ == '__main__':
    for fn in (gsb, xb, bud, forms, ai10, planner): fn(); print('made', fn.__name__)
