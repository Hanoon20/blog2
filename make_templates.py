"""Builds the downloadable .xlsx templates in public/downloads/. Run: python3 tools/make_templates.py
Only LibreOffice-safe functions (SUMIFS, COUNTIF, IF, EDATE, TODAY) are used so the files recalculate everywhere."""
import os
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'downloads'); os.makedirs(OUT, exist_ok=True)
AR = 'Arial'
HFILL = PatternFill('solid', fgColor='176B50'); HFONT = Font(name=AR, bold=True, color='FFFFFF', size=11)
INP = Font(name=AR, color='0000FF', size=11); CAL = Font(name=AR, color='000000', size=11)
BOLD = Font(name=AR, bold=True, size=11); NOTE = Font(name=AR, italic=True, color='66716B', size=10)
LINE = Border(bottom=Side(style='thin', color='DDE3DE'))
RED = PatternFill('solid', bgColor='F6E1DA', fgColor='F6E1DA'); GREEN = PatternFill('solid', bgColor='E5EEE8', fgColor='E5EEE8'); AMBER = PatternFill('solid', bgColor='F9E8C2', fgColor='F9E8C2')

def head(ws, cols, widths):
    for i, (t, w) in enumerate(zip(cols, widths), 1):
        c = ws.cell(row=1, column=i, value=t); c.fill = HFILL; c.font = HFONT; c.alignment = Alignment(vertical='center')
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[1].height = 24; ws.freeze_panes = 'A2'

def put(ws, row, col, v, font=CAL, fmt=None):
    c = ws.cell(row=row, column=col, value=v); c.font = font; c.border = LINE
    if fmt: c.number_format = fmt
    return c

def readme(wb, title, lines):
    ws = wb.create_sheet('Read me'); ws.column_dimensions['A'].width = 100
    ws['A1'] = title; ws['A1'].font = Font(name=AR, bold=True, size=14)
    for i, t in enumerate(lines, 3): ws.cell(row=i, column=1, value=t).font = Font(name=AR, size=11)
    ws.cell(row=len(lines) + 4, column=1, value='Sample rows are invented examples showing the expected format. Replace them with your own data.').font = NOTE

def inventory():
    wb = Workbook(); ws = wb.active; ws.title = 'Inventory'
    head(ws, ['SKU', 'Item', 'Category', 'Opening stock', 'Received', 'Used/Sold', 'On hand', 'Reorder level', 'Unit cost', 'Stock value', 'Status'], [12, 24, 16, 14, 12, 12, 12, 14, 12, 14, 12])
    data = [('PEN-01', 'Pens', 'Stationery', 100, 25, 0.5), ('PAP-01', 'Printer paper', 'Stationery', 50, 10, 2), ('TON-01', 'Toner', 'Supplies', 4, 2, 45), ('NBK-01', 'Notebooks', 'Stationery', 30, 10, 1.2)]
    for r in range(2, 102):
        d = data[r - 2] if r - 2 < len(data) else (None,) * 6
        for col, v in zip((1, 2, 3, 4), d[:4]): put(ws, r, col, v, INP, '#,##0' if col == 4 else None)
        put(ws, r, 8, d[4], INP, '#,##0'); put(ws, r, 9, d[5], INP, '#,##0.00')
        put(ws, r, 5, f'=IF($A{r}="","",SUMIFS(Transactions!$D:$D,Transactions!$B:$B,$A{r},Transactions!$C:$C,"In"))', CAL, '#,##0')
        put(ws, r, 6, f'=IF($A{r}="","",SUMIFS(Transactions!$D:$D,Transactions!$B:$B,$A{r},Transactions!$C:$C,"Out"))', CAL, '#,##0')
        put(ws, r, 7, f'=IF($A{r}="","",D{r}+E{r}-F{r})', CAL, '#,##0')
        put(ws, r, 10, f'=IF($A{r}="","",G{r}*I{r})', CAL, '#,##0.00')
        put(ws, r, 11, f'=IF($A{r}="","",IF(G{r}<=H{r},"Reorder","OK"))')
    ws.conditional_formatting.add('K2:K101', FormulaRule(formula=['$K2="Reorder"'], fill=RED, font=Font(name=AR, bold=True, color='C2553A')))
    ws['M1'] = 'Summary'; ws['M1'].font = BOLD; ws.column_dimensions['M'].width = 20; ws.column_dimensions['N'].width = 14
    for r, (lab, f, fmt) in enumerate([('Total stock value', '=SUM(J2:J101)', '#,##0.00'), ('Items to reorder', '=COUNTIF(K2:K101,"Reorder")', '0'), ('Products', '=COUNTA(A2:A101)', '0')], 2):
        ws.cell(row=r, column=13, value=lab).font = CAL; put(ws, r, 14, f, BOLD, fmt)
    t = wb.create_sheet('Transactions'); head(t, ['Date', 'SKU', 'Type', 'Quantity', 'Note'], [14, 12, 10, 12, 30])
    rows = [(date(2026, 11, 1), 'PEN-01', 'Out', 60, 'Office use'), (date(2026, 11, 3), 'PAP-01', 'Out', 45, 'Office use'), (date(2026, 11, 5), 'TON-01', 'In', 3, 'Supplier delivery'),
            (date(2026, 11, 10), 'PEN-01', 'Out', 20, 'Office use'), (date(2026, 11, 12), 'NBK-01', 'Out', 12, 'Office use')]
    for r in range(2, 502):
        v = rows[r - 2] if r - 2 < len(rows) else (None,) * 5
        for c, x in enumerate(v, 1): put(t, r, c, x, INP, 'yyyy-mm-dd' if c == 1 else None)
    dv = DataValidation(type='list', formula1='"In,Out"', allow_blank=True); t.add_data_validation(dv); dv.add('C2:C501')
    readme(wb, 'Inventory tracker: how to use', ['1. Add each product once on the Inventory sheet: SKU, item, category, opening stock, reorder level, unit cost (blue text).',
        '2. Log every delivery (In) and every sale or use (Out) on the Transactions sheet. Type the SKU exactly as it appears on Inventory.',
        '3. Black columns are formulas: Received, Used/Sold, On hand, Stock value, Status. Do not type over them.',
        '4. Status shows Reorder when On hand is at or below the reorder level. Formulas are filled for 100 products.',
        '5. Works in Excel. In Google Sheets use File > Import > Upload, then Replace spreadsheet or Insert new sheet(s).'])
    wb.save(os.path.join(OUT, 'inventory-tracker-template.xlsx'))

def expenses():
    wb = Workbook(); ws = wb.active; ws.title = 'Expenses'
    head(ws, ['Date', 'Category', 'Vendor', 'Description', 'Amount', 'Payment method'], [14, 16, 24, 30, 14, 18])
    rows = [(date(2026, 11, 2), 'Rent', 'Office landlord', 'Monthly rent', 900, 'Bank transfer'), (date(2026, 11, 5), 'Software', 'Cloud storage', 'Monthly plan', 12, 'Card'),
            (date(2026, 11, 8), 'Supplies', 'Stationery shop', 'Paper and pens', 38.5, 'Cash'), (date(2026, 11, 15), 'Travel', 'Taxi', 'Client visit', 24, 'Card'),
            (date(2026, 11, 20), 'Software', 'Accounting app', 'Monthly subscription', 25, 'Card'), (date(2026, 11, 25), 'Supplies', 'Stationery shop', 'Toner', 64.5, 'Card')]
    for r in range(2, 502):
        v = rows[r - 2] if r - 2 < len(rows) else (None,) * 6
        for c, x in enumerate(v, 1): put(ws, r, c, x, INP, 'yyyy-mm-dd' if c == 1 else ('#,##0.00' if c == 5 else None))
    s = wb.create_sheet('Summary'); s.column_dimensions['A'].width = 18; s.column_dimensions['B'].width = 16; s.column_dimensions['C'].width = 14
    for i, t in enumerate(['Category', 'Total', '% of total'], 1):
        c = s.cell(row=1, column=i, value=t); c.fill = HFILL; c.font = HFONT
    for i, cat in enumerate(['Rent', 'Software', 'Supplies', 'Travel', 'Marketing', 'Other'], 2):
        put(s, i, 1, cat, INP); put(s, i, 2, f'=SUMIFS(Expenses!$E:$E,Expenses!$B:$B,A{i})', CAL, '#,##0.00'); put(s, i, 3, f'=IF($B$8=0,0,B{i}/$B$8)', CAL, '0.0%')
    put(s, 8, 1, 'Total', BOLD); put(s, 8, 2, '=SUM(B2:B7)', BOLD, '#,##0.00'); put(s, 8, 3, '=SUM(C2:C7)', BOLD, '0.0%')
    for i, t in enumerate(['Month', 'Total'], 1):
        c = s.cell(row=11, column=i, value=t); c.fill = HFILL; c.font = HFONT
    put(s, 12, 1, date(2026, 1, 1), INP, 'mmm yyyy')
    for r in range(13, 24): put(s, r, 1, f'=EDATE(A{r-1},1)', CAL, 'mmm yyyy')
    for r in range(12, 24): put(s, r, 2, f'=SUMIFS(Expenses!$E:$E,Expenses!$A:$A,">="&A{r},Expenses!$A:$A,"<"&EDATE(A{r},1))', CAL, '#,##0.00')
    dv = DataValidation(type='list', formula1='=Summary!$A$2:$A$7', allow_blank=True); ws.add_data_validation(dv); dv.add('B2:B501')
    readme(wb, 'Expense tracker: how to use', ['1. Add one row per expense on the Expenses sheet (blue text). Pick the Category from the dropdown.',
        '2. The Summary sheet totals each category and each month automatically (black text = formulas).',
        '3. To add a category, overwrite "Marketing" or "Other" on Summary, or insert a row inside the list and copy the formulas.',
        '4. Change the first month in Summary!A12 to start your year anywhere.',
        '5. This is a record-keeping aid, not tax or accounting advice.'])
    wb.save(os.path.join(OUT, 'expense-tracker-template.xlsx'))

def payments():
    wb = Workbook(); ws = wb.active; ws.title = 'Payments'
    head(ws, ['Invoice #', 'Customer', 'Invoice date', 'Due date', 'Amount', 'Paid', 'Balance', 'Status', 'Days overdue'], [12, 24, 14, 14, 12, 12, 12, 14, 14])
    rows = [('INV-001', 'Acme Ltd', date(2026, 10, 1), date(2026, 10, 31), 500, 500), ('INV-002', 'Bright Co', date(2026, 10, 15), date(2026, 11, 14), 800, 300),
            ('INV-003', 'Acme Ltd', date(2026, 11, 10), date(2026, 12, 10), 400, 0), ('INV-004', 'Cedar Studio', date(2026, 9, 20), date(2026, 10, 20), 250, 0)]
    for r in range(2, 101):
        v = rows[r - 2] if r - 2 < len(rows) else (None,) * 6
        for c, x in enumerate(v, 1): put(ws, r, c, x, INP, 'yyyy-mm-dd' if c in (3, 4) else ('#,##0.00' if c in (5, 6) else None))
        put(ws, r, 7, f'=IF($A{r}="","",E{r}-F{r})', CAL, '#,##0.00')
        put(ws, r, 8, f'=IF($A{r}="","",IF(G{r}<=0,"Paid",IF(D{r}<TODAY(),"Overdue",IF(F{r}>0,"Part paid","Due"))))')
        put(ws, r, 9, f'=IF($A{r}="","",IF(AND(G{r}>0,D{r}<TODAY()),TODAY()-D{r},0))', CAL, '0')
    ws.conditional_formatting.add('H2:H100', FormulaRule(formula=['$H2="Overdue"'], fill=RED, font=Font(name=AR, bold=True, color='C2553A')))
    ws.conditional_formatting.add('H2:H100', FormulaRule(formula=['$H2="Paid"'], fill=GREEN))
    ws.conditional_formatting.add('H2:H100', FormulaRule(formula=['$H2="Part paid"'], fill=AMBER))
    s = wb.create_sheet('Summary'); s.column_dimensions['A'].width = 24; s.column_dimensions['B'].width = 16
    for r, (lab, f, fmt) in enumerate([('Total invoiced', '=SUM(Payments!E2:E100)', '#,##0.00'), ('Total paid', '=SUM(Payments!F2:F100)', '#,##0.00'), ('Outstanding', '=SUM(Payments!G2:G100)', '#,##0.00'),
            ('Overdue amount', '=SUMIFS(Payments!G2:G100,Payments!H2:H100,"Overdue")', '#,##0.00'), ('Overdue invoices', '=COUNTIF(Payments!H2:H100,"Overdue")', '0')], 1):
        s.cell(row=r, column=1, value=lab).font = BOLD; put(s, r, 2, f, CAL, fmt)
    for i, t in enumerate(['Customer', 'Balance'], 1):
        c = s.cell(row=8, column=i, value=t); c.fill = HFILL; c.font = HFONT
    for i, name in enumerate(['Acme Ltd', 'Bright Co', 'Cedar Studio', None, None], 9):
        put(s, i, 1, name, INP); put(s, i, 2, f'=IF(A{i}="","",SUMIFS(Payments!$G$2:$G$100,Payments!$B$2:$B$100,A{i}))', CAL, '#,##0.00')
    readme(wb, 'Customer payment tracker: how to use', ['1. Add one row per invoice on the Payments sheet: number, customer, dates, amount, and how much has been paid (blue text).',
        '2. Balance, Status and Days overdue are formulas. Status: Paid, Due, Part paid (not yet due), or Overdue (due date passed, balance above zero).',
        '3. Status uses TODAY(), so it updates each time you open the file.',
        '4. On the Summary sheet, type customer names in blue to see each customer\'s balance.',
        '5. Formulas are filled for 99 invoices.'])
    wb.save(os.path.join(OUT, 'customer-payment-tracker-template.xlsx'))


def planner():
    wb = Workbook(); ws = wb.active; ws.title = 'Planner'
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    head(ws, ['Time'] + days, [10] + [14] * 7)
    acts = ['Study', 'Work', 'Class', 'Exercise', 'Meals', 'Rest', 'Free']
    weekday = {'06:00': 'Exercise', '07:00': 'Meals', '08:00': 'Class', '09:00': 'Class', '10:00': 'Class', '12:00': 'Meals', '13:00': 'Study', '14:00': 'Study', '15:00': 'Study', '16:00': 'Rest', '19:00': 'Meals', '20:00': 'Free'}
    weekend = {'07:00': 'Exercise', '08:00': 'Meals', '10:00': 'Study', '11:00': 'Study', '13:00': 'Meals', '15:00': 'Rest', '19:00': 'Meals'}
    for i in range(16):
        r = i + 2; t = f'{6 + i:02d}:00'
        c = ws.cell(row=r, column=1, value=t); c.font = BOLD; c.border = LINE
        for d in range(7):
            v = (weekday if d < 5 else weekend).get(t)
            put(ws, r, d + 2, v, INP).alignment = Alignment(horizontal='center')
    dv = DataValidation(type='list', formula1='"' + ','.join(acts) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add('B2:H17')
    fills = {'Study': 'DCEBE3', 'Work': 'C9D6F2', 'Class': 'F9E8C2', 'Exercise': 'F6E1DA', 'Meals': 'EEF3EF', 'Rest': 'E8E2F3', 'Free': 'F3F3F3'}
    for a, col in fills.items():
        ws.conditional_formatting.add('B2:H17', FormulaRule(formula=[f'B2="{a}"'], fill=PatternFill('solid', bgColor=col, fgColor=col)))
    s2 = wb.create_sheet('Summary'); s2.column_dimensions['A'].width = 22; s2.column_dimensions['B'].width = 14; s2.column_dimensions['C'].width = 14
    for i, t in enumerate(['Activity', 'Hours this week', '% of planned'], 1):
        c = s2.cell(row=1, column=i, value=t); c.fill = HFILL; c.font = HFONT
    for i, a in enumerate(acts, 2):
        put(s2, i, 1, a, INP); put(s2, i, 2, f'=COUNTIF(Planner!$B$2:$H$17,A{i})', CAL, '0'); put(s2, i, 3, f'=IF($B$9=0,0,B{i}/$B$9)', CAL, '0.0%')
    put(s2, 9, 1, 'Total planned', BOLD); put(s2, 9, 2, '=SUM(B2:B8)', BOLD, '0'); put(s2, 9, 3, '=SUM(C2:C8)', BOLD, '0.0%')
    put(s2, 11, 1, 'Unplanned slots', BOLD); put(s2, 11, 2, '=COUNTBLANK(Planner!B2:H17)', BOLD, '0')
    readme(wb, 'Weekly planner: how to use', ['1. Each row is one hour from 06:00 to 21:00, each column is a day. Click a cell and pick an activity from the dropdown.',
        '2. Cells are coloured by activity automatically.', '3. The Summary sheet counts how many hours you planned for each activity and how many slots are still empty.',
        '4. To rename an activity, edit the dropdown list (Data > Data validation) and the matching name on the Summary sheet.',
        '5. In Google Sheets use File > Import > Upload. The dropdowns and colours are kept.'])
    wb.save(os.path.join(OUT, 'weekly-planner-template.xlsx'))

if __name__ == '__main__': inventory(); expenses(); payments(); planner(); print('ok')
