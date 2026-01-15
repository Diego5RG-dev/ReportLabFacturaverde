from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm, cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT

# --- 1. CONFIGURACIÓN DE COLORES (Extraídos visualmente de tu imagen) ---
COLOR_VERDE_OSCURO = colors.HexColor("#284518")  # El verde fuerte del encabezado y barra
COLOR_VERDE_CLARO = colors.HexColor("#C8DEB9")  # El verde suave del fondo y filas
COLOR_TEXTO = colors.HexColor("#000000")
COLOR_BLANCO = colors.HexColor("#FFFFFF")


# --- 2. FUNCIÓN PARA DIBUJAR EL FONDO (Barra lateral y Pie de página) ---
def dibujar_fondo(canvas, doc):
    """
    Esta función dibuja lo que NO cambia: la barra lateral decorativa
    y el pie de página. Se ejecuta en cada página.
    """
    canvas.saveState()

    # A. Barra Lateral Izquierda
    # 1. Parte superior oscura (pequeña)
    canvas.setFillColor(COLOR_VERDE_OSCURO)
    canvas.rect(0, A4[1] - 4 * cm, 1.5 * cm, 4 * cm, stroke=0, fill=1)

    # 2. Parte inferior clara (larga)
    canvas.setFillColor(COLOR_VERDE_CLARO)
    # Dejamos un hueco blanco y dibujamos hacia abajo
    canvas.rect(0, 2 * cm, 1.5 * cm, A4[1] - 6.5 * cm, stroke=0, fill=1)

    # 3. Bloque inferior decorativo (opcional, para igualar la imagen)
    canvas.rect(0, 0, 1.5 * cm, 1.5 * cm, stroke=0, fill=1)

    # B. Texto estático superior derecho (FACTURA SIMPLIFICADA)
    canvas.setFillColor(COLOR_VERDE_OSCURO)
    canvas.setFont("Helvetica-Bold", 14)
    canvas.drawRightString(A4[0] - 1 * cm, A4[1] - 2.5 * cm, "FACTURA SIMPLIFICADA")

    # C. Pie de página
    # Línea horizontal
    canvas.setStrokeColor(COLOR_TEXTO)
    canvas.setLineWidth(1)
    canvas.line(2.5 * cm, 3 * cm, A4[0] - 1 * cm, 3 * cm)

    # Texto de agradecimiento
    canvas.setFont("Helvetica-Bold", 10)
    canvas.setFillColor(colors.darkgrey)
    canvas.drawCentredString((A4[0] + 1.5 * cm) / 2, 2.5 * cm, "GRACIAS POR SU CONFIANZA")

    canvas.restoreState()


# --- 3. GENERACIÓN DEL DOCUMENTO ---
def crear_factura_perfecta():
    # Margen izquierdo amplio para no pisar la barra lateral verde
    doc = SimpleDocTemplate("factura_final.pdf", pagesize=A4,
                            leftMargin=2.5 * cm, rightMargin=1 * cm,
                            topMargin=3.5 * cm, bottomMargin=3.5 * cm)

    story = []
    estilos = getSampleStyleSheet()

    # --- ESTILOS PERSONALIZADOS ---
    estilo_titulo_empresa = ParagraphStyle(
        'TituloEmpresa', parent=estilos['Heading1'],
        textColor=COLOR_VERDE_OSCURO, fontSize=22, spaceAfter=10
    )
    estilo_datos = ParagraphStyle('Datos', parent=estilos['Normal'], fontSize=10, leading=14)
    estilo_negrita = ParagraphStyle('Negrita', parent=estilos['Normal'], fontName='Helvetica-Bold', fontSize=10,
                                    alignment=TA_RIGHT)
    estilo_normal_der = ParagraphStyle('NormalDer', parent=estilos['Normal'], alignment=TA_RIGHT)

    # --- SECCIÓN 1: CABECERA (Usamos una tabla para maquetar Izq/Der) ---

    # Columna Izquierda: Datos de la empresa
    datos_empresa = [
        Paragraph("<b>Nombre de tu Empresa</b>", estilo_titulo_empresa),
        Paragraph("<i>Dirección</i>", estilo_datos),
        Paragraph("<i>Ciudad y País</i>", estilo_datos),
        Paragraph("<i><b>CIF/NIF</b></i>", estilo_datos),
        Paragraph("<i><b>Teléfono</b></i>", estilo_datos),
        Paragraph("<i><b>Mail</b></i>", estilo_datos),
    ]

    # Columna Derecha: Logo y Datos Factura
    # Simulamos el logo con texto, podrías usar Image('logo.png')
    datos_factura = [
        Paragraph("<b>Logo de la Empresa</b>",
                  ParagraphStyle('Logo', textColor=COLOR_VERDE_OSCURO, fontSize=16, alignment=TA_RIGHT)),
        Spacer(1, 20),
        Table([
            [Paragraph("<b>Fecha Emisión</b>", estilo_negrita), Paragraph("DD/MM/AAAA", estilo_normal_der)],
            [Paragraph("<b>Número de Factura</b>", estilo_negrita), Paragraph("A0001", estilo_normal_der)]
        ], colWidths=[3.5 * cm, 3 * cm])
    ]

    # Tabla Maestra de Cabecera (Invisible)
    tabla_cabecera = Table([
        [datos_empresa, datos_factura]
    ], colWidths=[9 * cm, 7 * cm])

    tabla_cabecera.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),  # Alinear todo arriba
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))

    story.append(tabla_cabecera)
    story.append(Spacer(1, 1 * cm))

    # --- SECCIÓN 2: TABLA DE PRODUCTOS ---

    # Encabezados
    headers = ["Descripción", "Importe", "Cantidad", "Total"]

    # Datos EXACTOS de la imagen
    data = [
        headers,
        ["Producto 1", "3,2", "5", "16,00"],
        ["Producto 2", "2,1", "3", "6,30"],
        ["Producto 3", "2,9", "76", "220,40"],
        ["Producto 4", "5", "23", "115,00"],
        ["Producto 5", "4,95", "3", "14,85"],
        ["Producto 6", "6", "2", "12,00"],
    ]

    # Crear tabla
    t = Table(data, colWidths=[7 * cm, 3 * cm, 3 * cm, 3 * cm])

    # ESTILOS DE LA TABLA (Aquí está el truco visual)
    estilo_tabla = TableStyle([
        # Fondo Cabecera
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_VERDE_OSCURO),
        ('TEXTCOLOR', (0, 0), (-1, 0), COLOR_BLANCO),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),

        # Alineación de columnas de datos (Texto izq, Números centro/der)
        ('ALIGN', (0, 1), (0, -1), 'LEFT'),  # Descripción
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),  # Números centrados (como en la imagen)

        # Fondo Alterno (Zebra) - Empieza verde claro
        ('ROWBACKGROUNDS', (1, 0), (-1, -1), [COLOR_VERDE_CLARO, COLOR_BLANCO]),

        # Padding para que respire
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),

        # Grid invisible (o blanco si quieres separar celdas visualmente)
        ('GRID', (0, 0), (-1, -1), 0.5, COLOR_BLANCO),
    ])
    t.setStyle(estilo_tabla)
    story.append(t)

    # --- SECCIÓN 3: TOTAL ---
    # Tabla pequeña alineada a la derecha

    story.append(Spacer(1, 0.5 * cm))

    data_total = [
        ["TOTAL", "385 €"]
    ]

    # Nota: Usamos Table de nuevo para controlar el fondo exacto
    t_total = Table(data_total, colWidths=[3 * cm, 3 * cm])
    t_total.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_VERDE_OSCURO),
        ('TEXTCOLOR', (0, 0), (-1, -1), COLOR_BLANCO),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))

    # Para alinear la tabla a la derecha, la metemos en otra tabla invisible contenedora
    # o usamos hAlign='RIGHT'
    t_total.hAlign = 'RIGHT'

    story.append(t_total)

    # --- 4. CONSTRUIR ---
    # Pasamos 'dibujar_fondo' a onFirstPage y onLaterPages
    doc.build(story, onFirstPage=dibujar_fondo, onLaterPages=dibujar_fondo)
    print("Factura generada: factura_final.pdf")


if __name__ == "__main__":
    crear_factura_perfecta()