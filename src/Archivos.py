# Lectura, escritura y comprobantes de los archivos planos TXT.
import os

TIPOS = ["Petición", "Queja", "Reclamo", "Sugerencia"]

FORMATO_FECHA = "%d/%m/%Y %H:%M:%S"

CAMPOS = [
    "id", "nombre_completo", "tipo_documento", "numero_documento",
    "tipo_telefono", "telefono_contacto", "correo_electronico", "direccion",
    "tipo_solicitud", "fecha_radicacion", "canal_recepcion", "asunto_titulo",
    "descripcion_detallada", "tipo_mascota", "campus_relacionado",
    "fecha_maxima_respuesta", "estado_peticion", "fecha_respuesta"
]

# La carpeta data esta al mismo nivel que la carpeta src
CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))
CARPETA_PROYECTO = os.path.dirname(CARPETA_SRC)
CARPETA_DATOS = os.path.join(CARPETA_PROYECTO, "data")


def crear_carpeta_datos():
    if not os.path.exists(CARPETA_DATOS):
        os.makedirs(CARPETA_DATOS)


def nombre_sin_tilde(tipo):
    if tipo == "Petición":
        return "Peticion"
    return tipo


def ruta_archivo(tipo):
    return os.path.join(CARPETA_DATOS, nombre_sin_tilde(tipo) + ".txt")


def agregar_si_es_valido(registros, registro):
    # Solo se guardan registros que tengan un id numerico
    if registro.get("id", "").isdigit():
        for campo in CAMPOS:
            if campo not in registro:
                registro[campo] = ""
        registros.append(registro)


def leer_registros(tipo):
    registros = []
    registro = {}
    try:
        with open(ruta_archivo(tipo), "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.rstrip("\n")
                if linea == "---":
                    if registro:
                        agregar_si_es_valido(registros, registro)
                    registro = {}
                elif "=" in linea:
                    campo, valor = linea.split("=", 1)
                    if campo in CAMPOS:
                        registro[campo] = valor
        if registro:
            agregar_si_es_valido(registros, registro)
    except FileNotFoundError:
        pass
    return registros


def guardar_registros(tipo, registros):
    crear_carpeta_datos()
    with open(ruta_archivo(tipo), "w", encoding="utf-8") as archivo:
        for registro in registros:
            for campo in CAMPOS:
                valor = str(registro.get(campo, ""))
                archivo.write(campo + "=" + valor.replace("\n", " ") + "\n")
            archivo.write("---\n")


def siguiente_id(registros):
    mayor = 0
    for registro in registros:
        if int(registro["id"]) > mayor:
            mayor = int(registro["id"])
    return mayor + 1


def todos_los_registros():
    todos = []
    for tipo in TIPOS:
        for registro in leer_registros(tipo):
            todos.append(registro)
    return todos


def buscar_registro(registros, numero):
    for registro in registros:
        if int(registro["id"]) == int(numero):
            return registro
    return None


def generar_radicado(registro):
    # Todas las lineas del comprobante tienen exactamente 120 caracteres.
    lineas = []
    borde = "+" + "-" * 118 + "+"

    def agregar(texto):
        texto = str(texto)
        while len(texto) > 116:
            parte = texto[:116]
            lineas.append("| " + parte.ljust(116) + " |")
            texto = texto[116:]
        lineas.append("| " + texto.ljust(116) + " |")

    direccion = registro["direccion"]
    if direccion == "":
        direccion = "N/A"

    lineas.append(borde)
    agregar("HUELLITAS - COMPROBANTE DE RADICADO".center(116))
    agregar("Sistema de gestion de PQRS".center(116))
    lineas.append(borde)
    agregar("DATOS DEL RADICADO".center(116))
    agregar("Radicado: " + registro["tipo_solicitud"] + " No. " + str(registro["id"]).zfill(4))
    agregar("Fecha y hora de radicacion: " + registro["fecha_radicacion"])
    agregar("Estado: " + registro["estado_peticion"])
    agregar("Fecha maxima de respuesta: " + registro["fecha_maxima_respuesta"])
    if registro["fecha_respuesta"] != "":
        agregar("Fecha de respuesta: " + registro["fecha_respuesta"])
    lineas.append(borde)
    agregar("DATOS DEL SOLICITANTE".center(116))
    agregar("Nombre: " + registro["nombre_completo"])
    agregar("Documento: " + registro["tipo_documento"] + " " + registro["numero_documento"])
    agregar("Telefono: " + registro["tipo_telefono"] + " - " + registro["telefono_contacto"])
    agregar("Correo: " + registro["correo_electronico"])
    agregar("Direccion: " + direccion)
    lineas.append(borde)
    agregar("CLASIFICACION DE LA PQRS".center(116))
    agregar("Tipo de solicitud: " + registro["tipo_solicitud"])
    agregar("Canal de recepcion: " + registro["canal_recepcion"])
    agregar("Mascota: " + registro["tipo_mascota"])
    agregar("Campus: " + registro["campus_relacionado"])
    lineas.append(borde)
    agregar("ASUNTO".center(116))
    agregar(registro["asunto_titulo"])
    lineas.append(borde)
    return "\n".join(lineas)


def guardar_radicado(registro):
    crear_carpeta_datos()
    tipo = nombre_sin_tilde(registro["tipo_solicitud"])
    numero = str(registro["id"]).zfill(4)
    nombre = "Radicado_" + tipo + "_" + numero + ".txt"
    with open(os.path.join(CARPETA_DATOS, nombre), "w", encoding="utf-8") as archivo:
        archivo.write(generar_radicado(registro) + "\n")
    return nombre


def guardar_texto(nombre, lineas):
    crear_carpeta_datos()
    with open(os.path.join(CARPETA_DATOS, nombre), "w", encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")
    return nombre
