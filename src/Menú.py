from datetime import datetime, timedelta
import Validaciones
import Archivos
import Reportes

# HUELLITAS GESTOR DE PQRS

TIPOS = Archivos.TIPOS
DOCUMENTOS = ["CC", "TI", "CE", "PP", "NIT"]
TELEFONOS = ["Celular", "Fijo", "Corporativo", "Otro"]
CANALES = ["Presencial", "Correo electrónico", "Página web", "Teléfono", "Redes sociales", "Otro"]
MASCOTAS = ["Perro", "Gato"]
CAMPUS = [
    "Campus Medellín - Ciudad Universitaria",
    "Campus Medellín - Ciudadela Robledo",
    "Campus en el Área de la salud",
    "Campus Medellín - Sede de Posgrado",
    "Campus Medellín - Edificio San Ignacio",
    "Campus Medellín - Antigua Escuela de Derecho",
    "Campus Medellín - Edificio Antioquia",
    "Campus Medellín - Casas Patrimoniales",
    "Campus Medellín - Edificio de Extensión"
]
FORMATO_FECHA = Archivos.FORMATO_FECHA


def elegir(titulo, opciones):
    while True:
        print("\n" + "-" * 55)
        print(titulo)
        print("-" * 55)
        for i in range(len(opciones)):
            print(str(i + 1) + ". " + opciones[i])
        opcion = input("Selecciona una opcion: ").strip()
        if opcion.isdigit() and 1 <= int(opcion) <= len(opciones):
            return int(opcion) - 1
        print("Opcion no valida. Intenta nuevamente.")


def pedir_campo(etiqueta, validar, error):
    while True:
        valor = input(etiqueta).strip()
        if validar(valor):
            return valor
        print("Dato no valido:", error)


def crear_solicitud(tipo, numero):
    print("\n" + "=" * 55)
    print(("REGISTRAR " + tipo.upper()).center(55))
    print("=" * 55)

    nombre = pedir_campo("Nombre completo: ", Validaciones.nombre_valido,
                            "entre 3 y 100 caracteres, solo letras, espacios, apostrofes o guiones.")
    doc = DOCUMENTOS[elegir("Tipo de documento", DOCUMENTOS)]
    numero_doc = pedir_campo("Numero de documento: ", Validaciones.documento_valido,
                                "debe contener entre 3 y 15 digitos, sin letras ni simbolos.")
    tipo_tel = TELEFONOS[elegir("Tipo de telefono", TELEFONOS)]
    tel = pedir_campo("Telefono (10 digitos): ", Validaciones.telefono_valido,
                        "debe tener exactamente 10 digitos.")
    correo = pedir_campo("Correo electronico: ", Validaciones.correo_valido,
                            "ingresa un correo valido (ejemplo: persona@correo.com).")
    direccion = pedir_campo("Direccion (opcional, ENTER para omitir): ",
                            Validaciones.direccion_valida,
                            "si se escribe, debe tener entre 5 y 200 caracteres y solo usar letras, numeros y # - / .")

    canal = CANALES[elegir("Canal de recepcion", CANALES)]
    print("\nEscribe una frase corta que resuma el motivo de tu solicitud.")
    asunto = pedir_campo("Asunto (5 a 150 caracteres): ", Validaciones.asunto_valido,
                            "usa entre 5 y 150 caracteres y puntuacion basica.")
    print("\nExplica la situacion con detalle (20 a 2000 caracteres).")
    descripcion = pedir_campo("Descripcion: ", Validaciones.descripcion_valida,
                                "se requieren entre 20 y 2000 caracteres.")
    mascota = MASCOTAS[elegir("Tipo de mascota", MASCOTAS)]
    campus = CAMPUS[elegir("Campus relacionado", CAMPUS)]

    fecha = datetime.now()
    limite = fecha + timedelta(days=30)
    return {
        "id": str(numero),
        "nombre_completo": nombre,
        "tipo_documento": doc,
        "numero_documento": numero_doc,
        "tipo_telefono": tipo_tel,
        "telefono_contacto": tel,
        "correo_electronico": correo,
        "direccion": direccion,
        "tipo_solicitud": tipo,
        "fecha_radicacion": fecha.strftime(FORMATO_FECHA),
        "canal_recepcion": canal,
        "asunto_titulo": asunto,
        "descripcion_detallada": descripcion,
        "tipo_mascota": mascota,
        "campus_relacionado": campus,
        "fecha_maxima_respuesta": limite.strftime(FORMATO_FECHA),
        "estado_peticion": "Registrada",
        "fecha_respuesta": ""
    }


def registrar_pqrs():
    seleccion = elegir("TIPO DE PQRS", TIPOS + ["Volver al menu principal"])
    if seleccion == 4:
        return "menu"
    tipo = TIPOS[seleccion]

    while True:
        registros = Archivos.leer_registros(tipo)
        numero = Archivos.siguiente_id(registros)

        nuevo = crear_solicitud(tipo, numero)
        if not Validaciones.fecha_valida(nuevo["fecha_radicacion"]):
            print("La fecha de radicacion no es valida. La solicitud no se guardo.")
            return "menu"

        registros.append(nuevo)
        Archivos.guardar_registros(tipo, registros)
        nombre_txt = Archivos.guardar_radicado(nuevo)
        print("\nSOLICITUD REGISTRADA CORRECTAMENTE")
        print("Radicado:", tipo, str(numero).zfill(4))
        print("Fecha maxima de respuesta:", nuevo["fecha_maxima_respuesta"])
        print("Comprobante TXT: data/" + nombre_txt)
        print(Archivos.generar_radicado(nuevo))

        decision = elegir("¿QUE DESEAS HACER AHORA?", [
            "Registrar otra PQRS de tipo " + tipo, "Volver al menu principal", "Salir de Huellitas"
        ])
        if decision == 1:
            return "menu"
        if decision == 2:
            return "salir"


def pedir_radicado():
    tipo = TIPOS[elegir("TIPO DE PQRS", TIPOS)]
    numero = pedir_campo("Numero de radicado: ", Validaciones.solo_numeros,
                            "escribe un numero entero.")
    registros = Archivos.leer_registros(tipo)
    registro = Archivos.buscar_registro(registros, numero)
    return tipo, registros, registro


def consultar_pqrs():
    opcion = elegir("CONSULTAR PQRS", [
        "Mostrar solicitudes activas", "Consultar por tipo y radicado", "Volver al menu"
    ])
    if opcion == 2:
        return

    if opcion == 0:
        print("\nSOLICITUDES ACTIVAS (Registrada o En proceso)")
        activos = 0
        for registro in Archivos.todos_los_registros():
            if registro["estado_peticion"] != "Solucionada":
                print(registro["tipo_solicitud"], "#" + registro["id"], "-",
                        registro["estado_peticion"], "-", registro["asunto_titulo"],
                        "- vence:", registro["fecha_maxima_respuesta"])
                activos += 1
        if activos == 0:
            print("No hay PQRS activas.")
        else:
            print("Total activas:", activos)
    else:
        tipo, registros, registro = pedir_radicado()
        if registro is None:
            print("No existe ese radicado de", tipo)
        else:
            print("\n" + Archivos.generar_radicado(registro))

    input("\nPresiona ENTER para volver al menu...")


def cambiar_estado():
    tipo, registros, registro = pedir_radicado()
    if registro is None:
        print("No existe ese radicado de", tipo)
        input("Presiona ENTER para volver al menu...")
        return

    estado = registro["estado_peticion"]
    print("Estado actual:", estado)
    if estado == "Registrada":
        registro["estado_peticion"] = "En proceso"
    elif estado == "En proceso":
        registro["estado_peticion"] = "Solucionada"
        registro["fecha_respuesta"] = datetime.now().strftime(FORMATO_FECHA)
    else:
        print("La PQRS ya esta solucionada. No se puede avanzar mas.")
        input("Presiona ENTER para volver al menu...")
        return

    Archivos.guardar_registros(tipo, registros)
    Archivos.guardar_radicado(registro)
    print("Estado actualizado a:", registro["estado_peticion"])
    input("Presiona ENTER para volver al menu...")


# MENU PRINCIPAL - UNA SOLA INTERFAZ PARA EL ADMINISTRADOR
while True:
    print("\n" + "=" * 55)
    print("🐾 BIENVENIDO A HUELLITAS 🐾".center(55))
    print("Gestor de PQRS".center(55))
    print("=" * 55)
    print("1. Registrar PQRS")
    print("2. Consultar PQRS")
    print("3. Registrar cambio en PQRS")
    print("4. Estadisticas")
    print("5. Salir")

    opcion = input("Selecciona una opcion (1-5): ").strip()

    match opcion:
        case "1":
            resultado = registrar_pqrs()
            if resultado == "salir":
                break
        case "2":
            consultar_pqrs()
        case "3":
            cambiar_estado()
        case "4":
            Reportes.estadisticas()
            input("\nPresiona ENTER para volver al menu...")
        case "5":
            break
        case _:
            print("Opcion invalida. Intenta nuevamente.")

print("\nGracias por usar Huellitas 🐾")
