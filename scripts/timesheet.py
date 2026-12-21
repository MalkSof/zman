"""Writes the spreadsheet the blog gives away: site/planilla-horas-por-cliente.xlsx.

    python scripts/timesheet.py

Hours go in one sheet, payments in another, and a third one adds both up
per client for the month typed in it and divides them: the rate each client
really paid per hour. It opens in Excel, Google Sheets and LibreOffice.
Needs openpyxl. Run it again after changing it; the file is kept in the
repository so that building the site needs nothing but Python.
"""
import datetime, os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "planilla-horas-por-cliente.xlsx")
ROWS = 600      # lines ready to be filled in the sheets of hours and payments
CLIENTS = 20    # lines of the summary
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1F66BD")
NOTE = Font(italic=True, color="66645F")
MONTH = datetime.date(2027, 1, 1)


def header(sheet, row, titles, widths):
    for column, (title, width) in enumerate(zip(titles, widths), 1):
        cell = sheet.cell(row=row, column=column, value=title)
        cell.font, cell.fill, cell.alignment = HEAD, FILL, Alignment(vertical="center", wrap_text=True)
        sheet.column_dimensions[cell.column_letter].width = width
    sheet.row_dimensions[row].height = 32
    sheet.freeze_panes = sheet.cell(row=row + 1, column=1)


book = Workbook()

hours = book.active
hours.title = "Horas"
header(hours, 1, ["Fecha", "Cliente", "Qué hiciste", "Desde", "Hasta", "Horas", "¿Se cobra?"], [12, 22, 40, 9, 9, 9, 12])
examples = [
    (datetime.date(2027, 1, 4), "Cliente A (ejemplo)", "Reunión de arranque", datetime.time(10, 0), datetime.time(11, 0), "Sí"),
    (datetime.date(2027, 1, 4), "Cliente A (ejemplo)", "Diseño de la portada", datetime.time(11, 15), datetime.time(13, 30), "Sí"),
    (datetime.date(2027, 1, 5), "Cliente B (ejemplo)", "Mensajes y correcciones", datetime.time(9, 30), datetime.time(10, 10), "No"),
    (datetime.date(2027, 1, 5), "Cliente B (ejemplo)", "Cambios en el catálogo", datetime.time(14, 0), datetime.time(17, 45), "Sí"),
]
for row in range(2, ROWS + 2):
    if row - 2 < len(examples):
        day, client, task, start, end, charged = examples[row - 2]
        hours.cell(row=row, column=1, value=day)
        hours.cell(row=row, column=2, value=client)
        hours.cell(row=row, column=3, value=task)
        hours.cell(row=row, column=4, value=start)
        hours.cell(row=row, column=5, value=end)
        hours.cell(row=row, column=7, value=charged)
    hours.cell(row=row, column=1).number_format = "dd/mm/yyyy"
    hours.cell(row=row, column=4).number_format = "hh:mm"
    hours.cell(row=row, column=5).number_format = "hh:mm"
    # From one time to the other, in hours; MOD keeps it right past midnight.
    hours.cell(row=row, column=6, value='=IF(AND(D%d<>"",E%d<>""),ROUND(MOD(E%d-D%d,1)*24,2),"")' % (row, row, row, row)).number_format = "0.00"
charged = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
hours.add_data_validation(charged)
charged.add("G2:G%d" % (ROWS + 1))

payments = book.create_sheet("Cobros")
header(payments, 1, ["Fecha", "Cliente", "Importe", "Nota"], [12, 22, 16, 40])
for row, (day, client, amount, note) in enumerate([
        (datetime.date(2027, 1, 15), "Cliente A (ejemplo)", 300000, "Anticipo"),
        (datetime.date(2027, 1, 28), "Cliente B (ejemplo)", 180000, "Factura de enero")], 2):
    payments.cell(row=row, column=1, value=day)
    payments.cell(row=row, column=2, value=client)
    payments.cell(row=row, column=3, value=amount)
    payments.cell(row=row, column=4, value=note)
for row in range(2, ROWS + 2):
    payments.cell(row=row, column=1).number_format = "dd/mm/yyyy"
    payments.cell(row=row, column=3).number_format = "#,##0"

summary = book.create_sheet("Resumen")
summary["A1"] = "Mes (escribí su primer día)"
summary["A1"].font = Font(bold=True)
summary["B1"] = MONTH
summary["B1"].number_format = "dd/mm/yyyy"
summary["B1"].fill = PatternFill("solid", fgColor="E3EEFB")
summary["A2"] = "Escribí cada cliente igual que en las otras hojas. Las demás columnas se calculan solas."
summary["A2"].font = NOTE
header(summary, 4, ["Cliente", "Horas del mes", "Horas que se cobran", "Cobrado en el mes", "Tarifa real por hora"], [26, 14, 14, 18, 18])
last = ROWS + 1
within = lambda sheet: '%s!$A$2:$A$%d,">="&$B$1,%s!$A$2:$A$%d,"<"&EDATE($B$1,1)' % (sheet, last, sheet, last)
for row in range(5, 5 + CLIENTS):
    if row < 7:
        summary.cell(row=row, column=1, value="Cliente %s (ejemplo)" % "AB"[row - 5])
    summary.cell(row=row, column=2, value='=IF($A%d="","",SUMIFS(Horas!$F$2:$F$%d,Horas!$B$2:$B$%d,$A%d,%s))' % (row, last, last, row, within("Horas"))).number_format = "0.00"
    summary.cell(row=row, column=3, value='=IF($A%d="","",SUMIFS(Horas!$F$2:$F$%d,Horas!$B$2:$B$%d,$A%d,Horas!$G$2:$G$%d,"Sí",%s))' % (
        row, last, last, row, last, within("Horas"))).number_format = "0.00"
    summary.cell(row=row, column=4, value='=IF($A%d="","",SUMIFS(Cobros!$C$2:$C$%d,Cobros!$B$2:$B$%d,$A%d,%s))' % (row, last, last, row, within("Cobros"))).number_format = "#,##0"
    # What was paid, divided by every hour the client took, charged or not.
    summary.cell(row=row, column=5, value='=IF(OR($A%d="",B%d=""),"",IF(B%d>0,D%d/B%d,""))' % (row, row, row, row, row)).number_format = "#,##0"
total = 5 + CLIENTS
summary.cell(row=total, column=1, value="Total").font = Font(bold=True)
for column in "BCD":
    cell = summary["%s%d" % (column, total)]
    cell.value = "=SUM(%s5:%s%d)" % (column, column, total - 1)
    cell.font = Font(bold=True)
    cell.number_format = "#,##0" if column == "D" else "0.00"
summary["E%d" % total] = '=IF(B%d>0,D%d/B%d,"")' % (total, total, total)
summary["E%d" % total].font = Font(bold=True)
summary["E%d" % total].number_format = "#,##0"

guide = book.create_sheet("Cómo usarla")
guide.column_dimensions["A"].width = 110
for row, line in enumerate([
        "Planilla de horas por cliente · Tu Hora Vale",
        "",
        "1. En «Horas», anotá cada rato de trabajo: fecha, cliente, qué hiciste, desde y hasta. Las horas se calculan solas.",
        "2. Anotá también lo que no cobrás (mensajes, reuniones, correcciones) y poné «No» en la última columna. Ese tiempo es justo el que hay que ver.",
        "3. En «Cobros», anotá cada pago que recibís, con el mismo nombre de cliente.",
        "4. En «Resumen», escribí el primer día del mes que querés mirar y la lista de tus clientes.",
        "5. La tarifa real por hora es lo cobrado dividido por todas las horas que te llevó ese cliente, se cobren o no.",
        "",
        "Si cobrás en pesos y en dólares, usá una copia de la planilla para cada moneda.",
        "Borrá las filas de ejemplo antes de empezar.",
        "",
        "Cómo se usa, paso a paso: https://tuhoravale.com/blog/planilla-de-horas-por-cliente-excel/",
        "¿Preferís no anotar nada? Tu Hora Vale mide las horas de cada cliente sola. Es gratis: https://tuhoravale.com/",
], 1):
    guide.cell(row=row, column=1, value=line).alignment = Alignment(wrap_text=True, vertical="top")
guide["A1"].font = Font(bold=True, size=14)

book.properties.title = "Planilla de horas por cliente"
book.properties.creator = "Tu Hora Vale"
book.save(OUT)
print("written:", OUT)
