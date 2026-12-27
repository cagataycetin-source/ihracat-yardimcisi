"""Kullanim: excel.py liste.csv [cikti.xlsx]  -- 'Öncelik' dolu satirlar sari. Var olan dosyayi ezmez."""
import csv, os, re, sys

if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit('openpyxl yok. CSV dosyasi Excel ile dogrudan da acilabilir.')
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) == 3 else os.path.splitext(src)[0] + '.xlsx'
if os.path.exists(out):
    sys.exit(f'{out} zaten var; icinde yazilmis cevap olabilir, ustune yazilmadi.')
with open(src, encoding='utf-8-sig', newline='') as f:
    R = [r for r in csv.reader(f, delimiter=';') if r]
if not R or any(len(r) != len(R[0]) for r in R):
    sys.exit('CSV bos veya sutun sayilari tutmuyor; once listeyi duzeltin.')
H = R[0]
p = H.index('Öncelik') if 'Öncelik' in H else None
sayi = [h in ('Sıra', 'Puan', 'Öncelik') or h.endswith('$') for h in H]
wb = Workbook()
ws = wb.active
for i, r in enumerate(R, 1):
    for j, v in enumerate(r, 1):
        v = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', v)
        c = ws.cell(i, j, v)
        if i > 1 and sayi[j - 1] and re.fullmatch('[0-9]+', v):
            c.value = int(v)
            c.number_format = '#,##0'
        elif v:
            c.data_type = 's'  # siteden gelen '=...' veya '+90...' formul olarak calismasin
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if i == 1:
            c.font = Font(bold=True)
        elif p is not None and r[p]:
            c.fill = PatternFill('solid', fgColor='FFF2CC')
for j in range(1, len(H) + 1):
    ws.column_dimensions[get_column_letter(j)].width = 22
ws.freeze_panes = 'A2'
ws.auto_filter.ref = ws.dimensions
wb.save(out)
print(len(R) - 1, 'satir yazildi')
