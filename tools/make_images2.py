"""Second batch of feature images. Run: python3 tools/make_images2.py"""
import math
from make_images import *

def tile(c, b, label, big, note=''):
    c.shadow(b, 18); c.rr(b, 18, fill=DARK)
    c.tracked((b[0] + 28, b[1] + 38), label, F('Bold', 15), LGRN)
    c.text((b[0] + 28, b[1] + 112), big, F('ExtraBold', 84), '#FFFFFF')
    if note: c.text((b[0] + 28, b[3] - 30), note, F('Medium', 14), '#9FB5AA')

def sparkle(c, cx, cy, r):
    pts = []
    for i in range(8):
        a = i * math.pi / 4 - math.pi / 2; rr = r if i % 2 == 0 else r * .32; pts += [cx + rr * math.cos(a), cy + rr * math.sin(a)]
    c.poly(pts, '#FFFFFF')

def chipcell(c, x, y, t, bg, fg, f=None):
    f = f or F('Bold', 15); w = c.tw(t, f) + 28
    c.rr((x, y, x + w, y + 30), 15, fill=bg); c.text((x + 14, y + 15), t, f, fg); return w

def exp():
    c = C(); c.bg(); c.chip('EXCEL')
    rows = [('11-02', 'Rent', 'Office landlord', 900), ('11-05', 'Software', 'Cloud storage', 12), ('11-08', 'Supplies', 'Stationery shop', '38.50'),
            ('11-15', 'Travel', 'Taxi', 24), ('11-20', 'Software', 'Accounting app', 25), ('11-25', 'Supplies', 'Stationery shop', '64.50')]
    sheet(c, 60, 122, [100, 130, 190, 120], ['Date', 'Category', 'Vendor', 'Amount'], rows, title='Expenses', num=(3,))
    tile(c, (650, 122, 1140, 352), 'TOTAL EXPENSES', '1064', 'Rent 900 · Software 37 · Supplies 103 · Travel 24')
    c.arrow(630, 330, 600, 330, head=0.1) if False else None
    code_pill(c, 1140, 396, '=SUMIFS(E:E, B:B, "Software")', 19)
    c.pill(650, 476, 'Free .xlsx template included', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)
    c.save('track-business-expenses-excel.png')

def pay():
    c = C(); c.bg(a=(90, 620), b=(1160, 20)); c.chip('FREE TEMPLATES')
    rows = [('INV-001', 'Acme Ltd', '0', ('Paid', 'ok')), ('INV-002', 'Bright Co', '500', ('Overdue', 'warn')), ('INV-003', 'Acme Ltd', '400', ('Due', 'ok')), ('INV-004', 'Cedar Studio', '250', ('Overdue', 'warn'))]
    sheet(c, 590, 122, [120, 170, 110, 150], ['Invoice', 'Customer', 'Balance', 'Status'], rows, title='Payments', num=(2,))
    tile(c, (60, 122, 540, 352), 'OUTSTANDING', '1150', 'Overdue: 750 across 2 invoices')
    c.pill(60, 392, 'Status updates automatically', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)
    c.pill(60, 446, 'Free .xlsx template included', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)
    c.save('customer-payment-tracker-template.png')

def tenfn():
    c = C(); c.bg(); c.chip('GOOGLE SHEETS')
    c.pill(1140, 44, '10 functions for small business', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN, right=True)
    items = [('SUMIFS', 'conditional totals'), ('COUNTIFS', 'conditional counts'), ('IF', 'yes / no logic'), ('IFERROR', 'hide errors'), ('XLOOKUP', 'find a value'),
             ('FILTER', 'matching rows'), ('UNIQUE', 'remove duplicates'), ('ARRAYFORMULA', 'fill a column'), ('QUERY', 'SQL-style reports'), ('TEXT', 'format dates')]
    for i, (n, d) in enumerate(items):
        x = 60 + (i % 5) * 220; y = 130 + (i // 5) * 190; top = i in (0, 4, 8)
        c.shadow((x, y, x + 200, y + 160), 14, dy=6, blur=10, alpha=28)
        c.rr((x, y, x + 200, y + 160), 14, fill=DARK if top else '#FFFFFF', outline=None if top else BRD, w=1.2)
        c.rr((x + 18, y + 18, x + 56, y + 44), 7, fill=GRN if not top else LGRN); c.text((x + 37, y + 31), 'fx', F('ExtraBold', 14), '#FFFFFF' if not top else DARK, 'mm')
        c.text((x + 18, y + 92), n, M(18 if len(n) < 11 else 17), '#FFFFFF' if top else TXT)
        c.text((x + 18, y + 128), d, F('Medium', 15), '#9FB5AA' if top else MUT)
    c.save('google-sheets-functions-small-business.png')

def xl():
    c = C(); c.bg(); c.chip('EXCEL')
    for x0, name, dark, f1, lines, res in [(60, 'VLOOKUP', False, '=VLOOKUP("P002", A2:C4, 3, FALSE)', ['Looks to the right only', 'You count the columns'], 'x'), (640, 'XLOOKUP', True, '=XLOOKUP("P002", A2:A4, C2:C4)', ['Looks left or right', 'Built-in "not found"'], 'ok')]:
        b = (x0, 130, x0 + 500, 500); c.shadow(b, 18)
        c.rr(b, 18, fill=DARK if dark else '#FFFFFF', outline=None if dark else BRD, w=1.2)
        c.pill(x0 + 28, 158, name, F('ExtraBold', 15), LGRN if dark else SOFT, DARK if dark else MUT, h=32, padx=16)
        c.rr((x0 + 28, 218, x0 + 472, 276), 10, fill='#0b1a15' if dark else '#F4F7F4'); c.text((x0 + 46, 247), f1, M(18), '#EAF1EC' if dark else TXT)
        for i, t in enumerate(lines):
            y = 322 + i * 46; col = LGRN if dark else WARN
            c.circle(x0 + 46, y, 13, fill=GRN if dark else WARNS)
            if dark: c.check(x0 + 46, y, 28, 2.5)
            else: c.line((x0 + 40, y - 6, x0 + 52, y + 6), WARN, 2.5); c.line((x0 + 52, y - 6, x0 + 40, y + 6), WARN, 2.5)
            c.text((x0 + 72, y), t, F('SemiBold', 19), '#EAF1EC' if dark else TXT)
        c.text((x0 + 28, 450), 'Result', F('SemiBold', 15), '#9FB5AA' if dark else MUT); c.text((x0 + 110, 448), '3.25', F('ExtraBold', 34), '#FFFFFF' if dark else TXT)
    c.circle(600, 315, 28, fill='#FFFFFF', outline=BRD, w=1.5); c.text((600, 315), 'vs', F('ExtraBold', 20), GRN, 'mm')
    c.save('xlookup-vs-vlookup.png')

def drop():
    c = C(); c.bg(); c.chip('GOOGLE SHEETS')
    c.window((60, 120, 700, 540), 'Tasks')
    c.rr((61, 161, 699, 205), 0, fill=SOFT); c.text((80, 183), 'Task', F('Bold', 15), MUT); c.text((400, 183), 'Status', F('Bold', 15), MUT)
    ST = {'To do': ('#ECEFEC', MUT), 'In progress': ('#F9E8C2', '#8A6410'), 'Done': (SAGE, GRN)}
    tasks = [('Send quote to Acme', 'Done'), ('Order printer paper', 'In progress'), ('Update price list', 'To do'), ('Pay supplier invoice', 'Done')]
    for i, (t, s) in enumerate(tasks):
        y = 205 + i * 44; c.line((60, y, 700, y), BRD, 1); c.text((80, y + 22), t, F('Medium', 18), TXT); chipcell(c, 400, y + 7, s, *ST[s])
    c.shadow((396, 300, 640, 470), 12, dy=8, blur=12, alpha=50); c.rr((396, 300, 640, 470), 12, fill='#FFFFFF', outline=BRD, w=1.2)
    for i, s in enumerate(['To do', 'In progress', 'Done']):
        chipcell(c, 418, 322 + i * 46, s, *ST[s], f=F('Bold', 16))
    c.rr((396, 368, 640, 414), 0, fill=None); c.circle(620, 391, 9, fill=GRN); c.check(620, 391, 18, 2.2)
    steps = ['Select the cells', 'Data → Data validation', 'Criteria: Dropdown', 'Add your options']
    for i, t in enumerate(steps):
        y = 160 + i * 84; c.circle(770, y + 20, 18, fill=GRN); c.text((770, y + 20), str(i + 1), F('Bold', 18), '#FFFFFF', 'mm')
        c.text((806, y + 20), t, F('SemiBold', 21), TXT)
        if i < 3: c.line((770, y + 42, 770, y + 80), BRD, 2)
    c.save('google-sheets-dropdown-lists.png')

def imp():
    c = C(); c.bg(a=(1150, 600), b=(30, 20)); c.chip('GOOGLE SHEETS')
    code_pill(c, 1140, 40, '=IMPORTRANGE(A1, "Sales!A2:D")', 20)
    for y0, name, col in [(120, 'Sales North', GRN), (330, 'Sales South', '#B7D5C7')]:
        c.window((60, y0, 400, y0 + 170), name)
        for r in range(3):
            y = y0 + 60 + r * 36; c.line((60, y - 8, 400, y - 8), BRD, 1) if r else None
            for i, wd in enumerate([80, 100, 60]): c.rr((84 + [0, 110, 230][i], y, 84 + [0, 110, 230][i] + wd, y + 12), 6, fill=col if i == 2 else BRD)
    c.arrow(412, 215, 560, 270, w=3); c.arrow(412, 420, 560, 360, w=3)
    c.window((570, 150, 1140, 500), 'Combined (master sheet)')
    for r in range(6):
        y = 200 + r * 46
        if r < 3: c.rr((571, y, 1139, y + 46), 0, fill=SAGE) if False else None
        c.rr((571, y + 2, 1139, y + 44), 0, fill=SAGE if r < 3 else '#F1F7F3'); c.rr((571, y + 2, 577, y + 44), 0, fill=GRN if r < 3 else '#B7D5C7')
        for i, wd in enumerate([110, 150, 90]): c.rr((600 + [0, 150, 340][i], y + 17, 600 + [0, 150, 340][i] + wd, y + 29), 6, fill=GRN if (i == 2 and r < 3) else '#B7D5C7' if i == 2 else BRD)
    c.save('combine-google-sheets-importrange.png')

def piv():
    c = C(); c.bg(); c.chip('EXCEL')
    rows = [('Laptop', 1100, 2200, 900, 4200), ('Monitor', 400, 650, 250, 1300), ('Grand Total', 1500, 2850, 1150, 5500)]
    sheet(c, 60, 122, [170, 105, 105, 105, 120], ['Product', 'East', 'North', 'South', 'Total'], rows, hl=(2,), title='PivotTable', num=(1, 2, 3, 4))
    c.card((710, 122, 1140, 336)); c.text((734, 152), 'PivotTable Fields', F('Bold', 17), TXT)
    for i, (k, v) in enumerate([('Rows', 'Product'), ('Columns', 'Region'), ('Values', 'Sum of Amount')]):
        y = 184 + i * 46; c.text((734, y + 16), k, F('SemiBold', 15), MUT); c.rr((830, y, 1116, y + 34), 8, fill=SAGE); c.text((846, y + 17), v, F('SemiBold', 16), GRN)
    c.pill(60, 392, 'Insert → PivotTable', F('SemiBold', 18), '#FFFFFF', TXT, h=44, dot=GRN)
    c.pill(60, 452, 'Refresh when data changes', F('SemiBold', 18), '#FFFFFF', TXT, h=44, dot=GRN)
    c.save('excel-pivot-table-beginners.png')

def xdash():
    c = C(); c.bg(); c.chip('DASHBOARDS')
    c.window((60, 100, 1140, 570), 'Sales dashboard')
    c.card((84, 150, 300, 545), r=12); c.text((106, 176), 'Product', F('Bold', 18), TXT)
    for i, (t, on) in enumerate([('Laptop', True), ('Monitor', True), ('Keyboard', False)]):
        y = 206 + i * 56; c.rr((106, y, 278, y + 44), 8, fill=GRN if on else '#F1F4F1', outline=None if on else BRD, w=1.2)
        c.text((192, y + 22), t, F('SemiBold', 18), '#FFFFFF' if on else MUT, 'mm')
    c.text((106, 400), 'Click to filter every chart', F('Medium', 14), MUT)
    c.rr((324, 150, 720, 545), 12, outline=BRD, w=1.2); c.text((346, 176), 'Sales by region', F('Bold', 18), TXT)
    for i, (h, lab) in enumerate([(250, 'North'), (100, 'South'), (130, 'East')]):
        x = 366 + i * 112; c.rr((x, 500 - h, x + 70, 500), 6, fill=GRN if i == 0 else '#B7D5C7'); c.text((x + 35, 522), lab, F('SemiBold', 15), MUT, 'mm')
    c.rr((744, 150, 1116, 545), 12, outline=BRD, w=1.2); c.text((766, 176), 'Sales by product', F('Bold', 18), TXT)
    cx, cy, R = 930, 360, 100
    c.d.pieslice(c.sc((cx - R, cy - R, cx + R, cy + R)), -90, 185, fill=GRN); c.d.pieslice(c.sc((cx - R, cy - R, cx + R, cy + R)), 185, 270, fill='#B7D5C7')
    c.circle(cx, cy, 58, fill='#FFFFFF'); c.text((cx, cy), '76%', F('ExtraBold', 30), TXT, 'mm')
    c.save('excel-sales-dashboard-pivot-charts-slicers.png')

def backup():
    c = C(); c.bg(a=(1140, 40), b=(60, 640)); c.chip('AUTOMATION')
    c.window((60, 170, 340, 420), 'Sales')
    for r in range(4):
        y = 220 + r * 44; c.line((60, y, 340, y), BRD, 1) if r else None
        for i, wd in enumerate([70, 50, 50]): c.rr((84 + [0, 100, 170][i], y + 16, 84 + [0, 100, 170][i] + wd, y + 28), 6, fill=BRD)
    c.arrow(352, 300, 480, 300, dashed=True)
    c.circle(416, 250, 24, fill='#FFFFFF', outline=GRN, w=2.5); c.line((416, 250, 416, 235), GRN, 3); c.line((416, 250, 428, 257), GRN, 3)
    c.text((416, 346), 'weekly', F('Bold', 15), GRN, 'mm')
    c.window((490, 130, 1140, 510), 'Sheet backups')
    for i, d in enumerate(['2026-11-29', '2026-11-22', '2026-11-15', '2026-11-08']):
        y = 170 + i * 76; c.rr((510, y + 8, 1120, y + 68), 10, fill='#F4F7F4' if i else SAGE, outline=BRD, w=1)
        c.rr((530, y + 20, 562, y + 56), 6, fill=GRN if i == 0 else '#B7D5C7'); c.rr((540, y + 30, 552, y + 34), 2, fill='#FFFFFF'); c.rr((540, y + 40, 552, y + 44), 2, fill='#FFFFFF')
        c.text((582, y + 38), 'Sales - backup ' + d, F('SemiBold', 19), TXT)
        if i == 0: chipcell(c, 960, y + 19, 'Newest', GRN, '#FFFFFF', F('Bold', 14))
    c.text((815, 525), 'Dated copies saved to a Drive folder', F('Medium', 16), MUT, 'mm')
    c.save('google-sheets-automatic-backup-apps-script.png')

def aiclean():
    c = C(); c.bg(); c.chip('AI WORKFLOWS')
    code_pill(c, 1140, 40, '=PROPER(TRIM(A2))', 22)
    sheet(c, 60, 140, [430], ['Before'], [('  john SMITH ',), ('MARY  jones',), ('ali KHAN',), ('priya   nair',), ('DAVID lee',)], title='Messy names')
    sheet(c, 710, 140, [430], ['After'], [('John Smith',), ('Mary Jones',), ('Ali Khan',), ('Priya Nair',), ('David Lee',)], hl=(0, 1, 2, 3, 4), title='Clean names')
    c.arrow(502, 330, 698, 330, w=3.5, head=13)
    c.circle(600, 270, 28, fill=GRN); sparkle(c, 600, 270, 15)
    c.pill(60, 480, 'Test on a copy first', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)
    c.pill(300, 480, 'Keep private data out', F('SemiBold', 17), '#FFFFFF', TXT, h=40, dot=GRN)
    c.save('ai-clean-spreadsheet-data.png')

if __name__ == '__main__':
    for fn in (exp, pay, tenfn, xl, drop, imp, piv, xdash, backup, aiclean): fn(); print('made', fn.__name__)
