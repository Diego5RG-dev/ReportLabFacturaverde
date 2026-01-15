from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm, cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT

# --- 1. CONFIGURACIÓN DE COLORES ---
COLOR_VERDE_OSCURO = colors.HexColor("#204A1E")
COLOR_VERDE_CLARO = colors.HexColor("#D3E8D0")
COLOR_TEXTO = colors.HexColor("#000000")
COLOR_BLANCO = colors.HexColor("#FFFFFF")


# --- 2. FONDO (Igual que V2) ---
def dibujar_fondo(canvas, doc):
    canvas.saveState()

    # Barra Lateral
    canvas.setFillColor(COLOR_VERDE_OSCURO)
    canvas.rect(0, A4[1] - 4 * cm, 1.5 * cm, 4 * cm, stroke=0, fill=1)

    canvas.setFillColor(COLOR_VERDE_CLARO)
    canvas.rect(0, 2 * cm, 1.5 * cm, A4[1] - 6.8 * cm, stroke=0, fill=1)
    canvas.rect(0, 0, 1.5 * cm, 1.5 * cm, stroke=0, fill=1)

    # Título
    canvas.setFillColor(COLOR_VERDE_OSCURO)
    canvas.setFont("Helvetica-Bold", 14)
    canvas.drawRightString(A4[0] - 1 * cm, A4[1] - 2.5 * cm, "FACTURA SIMPLIFICADA")

    # Pie
    canvas.setStrokeColor(COLOR_TEXTO)
    canvas.setLineWidth(0.5)
    canvas.line(2.5 * cm, 3 * cm, A4[0] - 1 * cm, 3 * cm)

    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(colors.darkgrey)
    canvas.drawCentredString((A4[0] + 1.5 * cm) / 2, 2.5 * cm, "GRACIAS POR SU CONFIANZA")

    canvas.restoreState()


# --- 3. GENERACIÓN DEL DOCUMENTO ---
def crear_factura_final_v4():
    doc = SimpleDocTemplate("factura_final.pdf", pagesize=A4,
                            leftMargin=2.8 * cm, rightMargin=1 * cm,
                            topMargin=4 * cm, bottomMargin=3.5 * cm)

    story = []
    estilos = getSampleStyleSheet()

    # Estilos
    estilo_titulo_empresa = ParagraphStyle('TituloEmpresa', parent=estilos['Heading1'], textColor=COLOR_VERDE_OSCURO,
                                           fontSize=22, spaceAfter=8)
    estilo_datos = ParagraphStyle('Datos', parent=estilos['Normal'], fontSize=10, leading=13,
                                  textColor=COLOR_VERDE_OSCURO)
    estilo_negrita_verde = ParagraphStyle('NegritaV', parent=estilos['Normal'], fontName='Helvetica-Bold', fontSize=10,
                                          alignment=TA_RIGHT, textColor=COLOR_VERDE_OSCURO)
    estilo_normal_der_verde = ParagraphStyle('NormalDerV', parent=estilos['Normal'], alignment=TA_RIGHT,
                                             textColor=COLOR_VERDE_OSCURO)

    # Cabecera (Empresa + Factura)
    datos_empresa = [
        Paragraph("<b>Nombre de tu Empresa</b>", estilo_titulo_empresa),
        Paragraph("<i>Dirección</i>", estilo_datos),
        Paragraph("<i>Ciudad y País</i>", estilo_datos),
        Paragraph("<i><b>CIF/NIF</b></i>", estilo_datos),
        Paragraph("<i><b>Teléfono</b></i>", estilo_datos),
        Paragraph("<i><b>Mail</b></i>", estilo_datos),
    ]

    datos_factura = [
        Paragraph("<b>Logo de la Empresa</b>",
                  ParagraphStyle('Logo', textColor=COLOR_VERDE_OSCURO, fontSize=16, alignment=TA_RIGHT)),
        Spacer(1, 1.5 * cm),
        Table([
            [Paragraph("<b>Fecha Emisión</b>", estilo_negrita_verde), Paragraph("DD/MM/AAAA", estilo_normal_der_verde)],
            [Paragraph("<b>Número de Factura</b>", estilo_negrita_verde), Paragraph("A0001", estilo_normal_der_verde)]
        ], colWidths=[4 * cm, 3.5 * cm])
    ]

    tabla_cabecera = Table([[datos_empresa, datos_factura]], colWidths=[8 * cm, 8 * cm])
    tabla_cabecera.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(tabla_cabecera)
    story.append(Spacer(1, 1.2 * cm))

    # --- TABLA DE PRODUCTOS (CORREGIDA) ---
    headers = ["Descripción", "Importe", "Cantidad", "Total"]
    data = [
        headers,
        ["Producto 1", "3,2", "5", "16,00"],
        ["Producto 2", "2,1", "3", "6,30"],
        ["Producto 3", "2,9", "76", "220,40"],
        ["Producto 4", "5", "23", "115,00"],
        ["Producto 5", "4,95", "3", "14,85"],
        ["Producto 6", "6", "2", "12,00"],
    ]

    t = Table(data, colWidths=[7.5 * cm, 3 * cm, 3 * cm, 3 * cm], hAlign='LEFT')

    estilo_tabla = TableStyle([
        # 1. CABECERA: Fondo Verde Oscuro, Texto Blanco (Como en V2)
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_VERDE_OSCURO),
        ('TEXTCOLOR', (0, 0), (-1, 0), COLOR_BLANCO),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('PADDING', (0, 0), (-1, 0), 8),

        # 2. CUERPO DE DATOS: Fondo Verde Claro UNIFORME (Sin cebra)
        # Aplicamos el fondo desde la fila 1 columna 0 hasta el final
        ('BACKGROUND', (0, 1), (-1, -1), COLOR_VERDE_CLARO),

        # Alineaciones
        ('ALIGN', (0, 1), (0, -1), 'LEFT'),  # Descripción alineada izquierda
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),  # Números centrados

        # Paddings
        ('TOPPADDING', (0, 1), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 7),

        # Rejilla blanca para separar filas (necesaria porque no hay alternancia de color)
        ('GRID', (0, 0), (-1, -1), 0.5, COLOR_BLANCO),
    ])
    t.setStyle(estilo_tabla)
    story.append(t)

    # --- TOTAL (Como en V2) ---
    story.append(Spacer(1, 0.5 * cm))
    data_total = [["TOTAL", "385 €"]]
    t_total = Table(data_total, colWidths=[3.5 * cm, 3.5 * cm])

    t_total.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_VERDE_OSCURO),  # Fondo Oscuro
        ('TEXTCOLOR', (0, 0), (-1, -1), COLOR_BLANCO),  # Texto Blanco
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('PADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 2, COLOR_BLANCO),  # Separador blanco grueso
    ]))

    t_total.hAlign = 'RIGHT'
    story.append(t_total)

    doc.build(story, onFirstPage=dibujar_fondo, onLaterPages=dibujar_fondo)
    print("Factura v4 generada correctamente.")


if __name__ == "__main__":
    crear_factura_final_v4()