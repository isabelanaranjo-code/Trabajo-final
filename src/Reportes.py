# 1 estadistica obligatoria y 5 estadisticas adicionales
from datetime import datetime
import Archivos

FORMATO_FECHA = Archivos.FORMATO_FECHA


def leer_fecha(texto):
    try:
        return datetime.strptime(texto, FORMATO_FECHA)
    except ValueError:
        return None


def contar(registros, campo, valor):
    cantidad = 0
    for registro in registros:
        if registro[campo] == valor:
            cantidad += 1
    return cantidad


def estadisticas():
    registros = Archivos.todos_los_registros()
    lineas = []
    lineas.append("=" * 55)
    lineas.append("ESTADISTICAS DE HUELLITAS".center(55))
    lineas.append("Generado: " + datetime.now().strftime(FORMATO_FECHA))
    lineas.append("=" * 55)

    if len(registros) == 0:
        print("\n" + "\n".join(lineas))
        print("No existen solicitudes registradas.")
        return

    # Estadistica obligatoria: promedio entero de dias de respuesta
    dias_totales = 0
    resueltas = 0
    for registro in registros:
        if registro["estado_peticion"] == "Solucionada":
            inicio = leer_fecha(registro["fecha_radicacion"])
            fin = leer_fecha(registro["fecha_respuesta"])
            if inicio is not None and fin is not None:
                dias_totales += (fin.date() - inicio.date()).days
                resueltas += 1
    lineas.append("")
    lineas.append("ESTADISTICA OBLIGATORIA: TIEMPO DE RESPUESTA")
    if resueltas > 0:
        promedio = dias_totales / resueltas
        # Redondeo normal: 2.5 queda en 3
        promedio_entero = int(promedio + 0.5)
        lineas.append("Promedio de dias de respuesta: " + str(promedio_entero))
        lineas.append("Solicitudes solucionadas tenidas en cuenta: " + str(resueltas))
    else:
        lineas.append("Promedio de dias: sin solicitudes solucionadas")

    # 1. Cantidad de documentos por tipo
    lineas.append("")
    lineas.append("1. CANTIDAD POR TIPO DE PQRS")
    for tipo in Archivos.TIPOS:
        lineas.append(tipo + ": " + str(contar(registros, "tipo_solicitud", tipo)))

    # 2. Solicitudes relacionadas con perros y gatos
    lineas.append("")
    lineas.append("2. CANTIDAD POR MASCOTA")
    for mascota in ["Perro", "Gato"]:
        lineas.append(mascota + ": " + str(contar(registros, "tipo_mascota", mascota)))

    # 3. Solicitudes en cada uno de los estados
    lineas.append("")
    lineas.append("3. CANTIDAD POR ESTADO")
    for estado in ["Registrada", "En proceso", "Solucionada"]:
        lineas.append(estado + ": " + str(contar(registros, "estado_peticion", estado)))

    # 4. Documento o documentos con fecha de radicacion mas antigua
    lineas.append("")
    lineas.append("4. RADICADOS MAS ANTIGUOS")
    fecha_antigua = None
    for registro in registros:
        fecha = leer_fecha(registro["fecha_radicacion"])
        if fecha is not None:
            if fecha_antigua is None or fecha < fecha_antigua:
                fecha_antigua = fecha
    for registro in registros:
        fecha = leer_fecha(registro["fecha_radicacion"])
        if fecha is not None and fecha == fecha_antigua:
            lineas.append(registro["tipo_solicitud"] + " #" + registro["id"]
                            + " - " + registro["fecha_radicacion"])

    # 5. Registros activos proximos a vencer (0 a 5 dias calendario)
    lineas.append("")
    lineas.append("5. SOLICITUDES PROXIMAS A VENCER (0 A 5 DIAS)")
    hoy = datetime.now().date()
    cantidad = 0
    for registro in registros:
        limite = leer_fecha(registro["fecha_maxima_respuesta"])
        if registro["estado_peticion"] != "Solucionada" and limite is not None:
            dias_restantes = (limite.date() - hoy).days
            if 0 <= dias_restantes <= 5:
                lineas.append(registro["tipo_solicitud"] + " #" + registro["id"]
                                + " - faltan " + str(dias_restantes) + " dias")
                cantidad += 1
    if cantidad == 0:
        lineas.append("No hay solicitudes proximas a vencer.")

    lineas.append("")
    lineas.append("TOTAL DE REGISTROS: " + str(len(registros)))

    print("\n" + "\n".join(lineas))
    nombre = Archivos.guardar_texto("Estadisticas.txt", lineas)
    print("\nReporte exportado en data/" + nombre)
