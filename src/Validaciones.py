# Validaciones de los datos solicitados por Huellitas
from datetime import datetime

FORMATO_FECHA = "%d/%m/%Y %H:%M:%S"


def solo_numeros(texto):
    if texto == "":
        return False
    for caracter in texto:
        if caracter not in "0123456789":
            return False
    return True


def nombre_valido(nombre):
    if len(nombre) < 3 or len(nombre) > 100:
        return False
    letras = "abcdefghijklmnñopqrstuvwxyzáéíóúü"
    letras += letras.upper()
    cantidad_letras = 0
    for caracter in nombre:
        if caracter in letras:
            cantidad_letras += 1
        elif caracter not in " '-":
            return False
    # Evita nombres hechos solo de espacios, guiones o apostrofes
    return cantidad_letras >= 2


def documento_valido(numero):
    return 3 <= len(numero) <= 15 and solo_numeros(numero)


def telefono_valido(telefono):
    return len(telefono) == 10 and solo_numeros(telefono)


def correo_valido(correo):
    if len(correo) > 254 or correo.count("@") != 1 or " " in correo:
        return False
    usuario, dominio = correo.split("@")
    if usuario == "" or dominio == "" or "." not in dominio:
        return False
    if usuario.startswith(".") or usuario.endswith(".") or ".." in usuario:
        return False
    for caracter in usuario:
        if not (caracter.isalnum() or caracter in "._+-"):
            return False
    partes = dominio.split(".")
    for parte in partes:
        if parte == "" or parte.startswith("-") or parte.endswith("-"):
            return False
        for caracter in parte:
            if not (caracter.isalnum() or caracter == "-"):
                return False
    ultima = partes[len(partes) - 1]
    if len(ultima) < 2 or not ultima.isalpha():
        return False
    return True


def direccion_valida(direccion):
    if direccion == "":  # La direccion es opcional.
        return True
    if len(direccion) < 5 or len(direccion) > 200:
        return False
    for caracter in direccion:
        if not (caracter.isalnum() or caracter in " #-/."):
            return False
    return True


def asunto_valido(asunto):
    if len(asunto) < 5 or len(asunto) > 150:
        return False
    for caracter in asunto:
        if not (caracter.isalnum() or caracter in " .,;:!?¿¡()-_/+'\"#"):
            return False
    return True


def descripcion_valida(descripcion):
    if descripcion.strip() == "":
        return False
    return 20 <= len(descripcion) <= 2000


def fecha_valida(texto):
    # La fecha debe tener el formato del sistema y no puede ser futura
    try:
        fecha = datetime.strptime(texto, FORMATO_FECHA)
    except ValueError:
        return False
    return fecha <= datetime.now()
