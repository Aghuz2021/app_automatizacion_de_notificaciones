"""Genera notificaciones PDF a partir del JSON de Gold."""

import glob
import json
import os
from collections import defaultdict
from datetime import datetime
from fpdf import FPDF


MESES = [
    "enero", "febrero", "marzo", "abril",
    "mayo", "junio", "julio", "agosto",
    "septiembre", "octubre", "noviembre", "diciembre"
]

PLANTILLA_CUERPO = (
    "La Dirección de Hábitat, Vivienda y Regularización Dominial, "
    "en su carácter de autoridad de aplicación, dependiente de la "
    "Dirección General de Desarrollo Humano y Hábitat del Municipio "
    "de Tres de Febrero y con relación al convenio firmado entre "
    "la Municipalidad y Ud titulado "
    '**"CONVENIO DE ADHESIÓN AL PROGRAMA DE REGULARIZACIÓN Y '
    'TRANSFERENCIA DOMINIAL DEL BARRIO ALTOS DE PODESTA"** '
    "suscripto en fecha **{Fecha de firma convenio}**, "
    "que tiene como objetivo la transferencia del dominio de la "
    "vivienda atento que UD ha incumplido con el pago de "
    "**{Cantidad de meses que debe} cuotas**. Asimismo intimamos fehacientemente a la "
    "regularización de todas las sumas adeudadas en concepto de "
    "capital, más sus intereses, en los próximos 180 días de "
    "recibida la presente, bajo apercibimiento de aplicar la "
    "cláusula cuarta del convenio de adhesión al programa de "
    "acuerdo al artículo 13 de la ordenanza nro 3595/22, "
    "y se caduque el convenio mencionado en el párrafo ut supra "
    "de pleno derecho."
)


def limpiar(texto):
    """Limpia caracteres incompatibles con Helvetica."""
    return str(texto).encode("latin-1", errors="replace").decode("latin-1")


def buscar_json_en_gold(carpeta_gold: str, nombre_base: str) -> str:
    """
    Busca el archivo JSON dentro de backend/data/gold/ y cualquiera de sus
    subcarpetas de fecha (ej. gold/2026-12-12/archivo.json).
    Si hay más de uno con el mismo nombre, devuelve el modificado más recientemente.
    """
    nombre_archivo_json = f"{nombre_base}.json"
    patron = os.path.join(carpeta_gold, "**", nombre_archivo_json)
    coincidencias = glob.glob(patron, recursive=True)

    if not coincidencias:
        raise FileNotFoundError(
            f"No se encontró '{nombre_archivo_json}' dentro de {carpeta_gold} ni en sus subcarpetas."
        )

    return max(coincidencias, key=os.path.getmtime)


def obtener_cuotas_num(reg: dict) -> int:
    """Convierte la cantidad de cuotas a entero para poder ordenar correctamente."""
    valor = reg.get("Cantidad de meses que debe (se auto completa)")
    if valor is None:
        valor = reg.get("Cantidad de meses que debe") or reg.get("Cuotas") or 0
    try:
        return int(float(valor))
    except (ValueError, TypeError):
        return 0


def generar_notificaciones_desde_json(nombre_base, plantilla=PLANTILLA_CUERPO):
    """Lee el JSON de Gold (buscándolo en las subcarpetas de fecha) y genera un PDF."""

    # Ubicación base de Gold
    carpeta_gold = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "data", "gold")
    )

    nombre_base = os.path.splitext(nombre_base)[0]

    # Búsqueda automática en gold/ y sus subcarpetas por fecha
    ruta_json = buscar_json_en_gold(carpeta_gold, nombre_base)

    # Leer JSON
    with open(ruta_json, "r", encoding="utf-8") as archivo:
        registros = json.load(archivo)

    if not isinstance(registros, list) or not registros:
        raise ValueError("El JSON no contiene registros válidos.")

    # Ordenar registros por cantidad de cuotas (mayor a menor)
    # Si querés de menor a mayor, quitá "reverse=True"
    registros.sort(key=obtener_cuotas_num, reverse=True)

    # Fecha actual
    hoy = datetime.now()
    fecha = f"{hoy.day} de {MESES[hoy.month - 1]} del {hoy.year}"

    # Crear PDF
    pdf = FPDF("P", "mm", "A4")
    pdf.set_margins(25, 25, 25)
    pdf.set_auto_page_break(False)

    # Ruta del logo (guardalo en backend/assets/logo_vivienda.png)
    ruta_logo = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "assets", "logo_vivienda.png")
    )
    ancho_logo = 25  # ancho en mm

    # Generar una notificación por persona
    for reg in registros:
        datos = defaultdict(lambda: "S/D", reg)
        datos.setdefault("Titular 1", datos["Nombre"])
        datos.setdefault("Titular 2", "")
        datos.setdefault("Cuenta Completa", datos["Cuenta"])
        datos.setdefault(
            "Cantidad de meses que debe",
            datos["Cantidad de meses que debe (se auto completa)"]
        )
        datos.setdefault("Fecha de firma convenio", "")

        # Armar el texto de Titular / Titulares
        titular_1 = str(datos["Titular 1"]).strip()
        titular_2 = str(datos["Titular 2"]).strip()

        if titular_2 and titular_2.lower() not in ("s/d", "none", "nan", "-"):
            texto_titulares = f"Titulares: {titular_1} y {titular_2}"
        else:
            texto_titulares = f"Titular: {titular_1}"

        pdf.add_page()

        # Imagen centrada en el encabezado
        if os.path.exists(ruta_logo):
            x_centrado = (pdf.w - ancho_logo) / 2
            pdf.image(ruta_logo, x=x_centrado, y=12, w=ancho_logo)
            pdf.set_y(52)  # ajusta este valor si tu logo es más alto o más bajo

        pdf.set_font("Helvetica", size=11)

        # Encabezado
        pdf.cell(
            0, 8,
            limpiar(f"Ciudad de Caseros, {fecha}"),
            align="R",
            new_x="LMARGIN",
            new_y="NEXT"
        )

        pdf.ln(14)

        pdf.cell(
            0, 6,
            limpiar(f"Cuenta N°: {datos['Cuenta Completa']}"),
            new_x="LMARGIN",
            new_y="NEXT"
        )

        pdf.cell(
            0, 6,
            limpiar(f"Manzana {datos['Manzana']} Casa {datos['Casa']}"),
            new_x="LMARGIN",
            new_y="NEXT"
        )

        pdf.ln(2)

        pdf.multi_cell(
            0, 6,
            limpiar(texto_titulares)
        )

        pdf.ln(8)

        # Cuerpo de la notificación
        cuerpo = plantilla.format_map(datos)

        pdf.multi_cell(
            0, 6,
            limpiar(cuerpo),
            align="J",
            markdown=True
        )

        pdf.ln(14)

        # Cierre
        pdf.cell(0, 6, "Queda Ud. notificado.")

    # Guardar PDF en la misma subcarpeta de fecha donde estaba el JSON
    carpeta_destino_pdf = os.path.dirname(ruta_json)
    nombre_pdf = f"{nombre_base}_notificaciones.pdf"
    ruta_pdf = os.path.join(carpeta_destino_pdf, nombre_pdf)

    pdf.output(ruta_pdf)

    return {
        "ruta_pdf": ruta_pdf,
        "nombre_pdf": nombre_pdf,
        "cantidad": len(registros),
        "fecha_creacion": fecha
    }