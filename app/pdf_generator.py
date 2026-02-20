from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

def generar_pdf(nombre, apellido, email):
    file_path = f"voucher_{nombre}.pdf"
    doc = SimpleDocTemplate(file_path)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("CodeDelta - Voucher de Proyecto", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    data = [
        ["Nombre:", nombre],
        ["Apellido:", apellido],
        ["Email:", email],
        ["Estado:", "Proyecto en proceso"]
    ]

    table = Table(data)
    elements.append(table)

    doc.build(elements)

    return file_path