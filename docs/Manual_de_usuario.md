# Manual de usuario - Huellitas

Proyecto final de Algoritmia y Programación · Universidad de Antioquia · 2026-2

## 1. Introducción

Huellitas es un programa de consola que permite al administrador registrar y gestionar peticiones, quejas, reclamos y sugerencias (PQRS) relacionadas con la atención de perros y gatos en los campus universitarios. Este manual explica cómo utilizar cada opción sin necesidad de modificar el código.

## 2. Requisitos y ejecución

Para utilizar Huellitas se requiere **Python 3.10 o superior**. No es necesario instalar paquetes externos ni utilizar una base de datos. Se recomienda Visual Studio Code con la extensión de Python.

### 2.1. Obtener el proyecto

Puedes descargar el proyecto desde GitHub de cualquiera de estas dos formas:

- **Descargar ZIP:** en la página del repositorio haz clic en **Code > Download ZIP** y descomprime el archivo.
- **Clonar con Git:** copia la URL del repositorio (**Code > HTTPS**) y ejecuta en una terminal:

  ```bash
  git clone URL_DEL_REPOSITORIO
  ```

Conserva la estructura de carpetas del repositorio:

```text
/
├── src/      Código fuente (menu.py, archivos.py, validaciones.py, reportes.py)
├── docs/     Manual de usuario y documentación
├── images/   Logo y diagramas
└── data/     Peticion.txt, Queja.txt, Reclamo.txt, Sugerencia.txt y comprobantes
```

### 2.2. Ejecutar Huellitas

Abre la carpeta del proyecto en Visual Studio Code (**Archivo > Abrir carpeta**), abre una terminal (**Terminal > Nueva terminal**) y, desde la raíz del proyecto, ejecuta:

```bash
python src/menu.py
```

Si tu equipo utiliza `python3` o `py`, ejecuta `python3 src/menu.py` o `py src/menu.py`. También puedes abrir `src/menu.py` y seleccionar **Run Python File**. Para comprobar la versión instalada usa `python --version`.

## 3. Menú principal

Escribe el número de la opción que deseas utilizar y presiona Enter. El programa vuelve al menú cuando termina una operación.

```text
=======================================================
              🐾 BIENVENIDO A HUELLITAS 🐾
                    Gestor de PQRS
=======================================================
1. Registrar PQRS
2. Consultar PQRS
3. Registrar cambio en PQRS
4. Estadisticas
5. Salir
Selecciona una opcion (1-5):
```

*Menú principal de Huellitas.*

## 4. Registrar una PQRS

1. Selecciona la opción 1 del menú principal. Escoge el tipo de solicitud: 1 Petición, 2 Queja, 3 Reclamo o 4 Sugerencia. La opción 5 regresa al menú principal.

2. Completa los campos solicitados. Para los campos con opciones numeradas, escribe el número que corresponda.

| **Campo**               | **Cómo diligenciarlo**                                                                      |
|-------------------------|---------------------------------------------------------------------------------------------|
| **Nombre completo**     | De 3 a 100 caracteres. Letras (con tildes y ñ), espacios, apóstrofes y guiones. Sin números. |
| **Tipo de documento**   | CC, TI, CE, PP o NIT.                                                                       |
| **Número de documento** | De 3 a 15 dígitos, sin puntos, letras ni espacios.                                          |
| **Tipo de teléfono**    | Celular, fijo, corporativo u otro.                                                          |
| **Teléfono**            | Exactamente 10 dígitos, para cualquier tipo.                                                |
| **Correo electrónico**  | Máximo 254 caracteres, un solo @ y un dominio válido, por ejemplo, persona@correo.com.      |
| **Dirección**           | Opcional. Si se escribe, de 5 a 200 caracteres; letras, números, espacios y signos \# - / . |
| **Canal de recepción**  | Presencial, correo electrónico, página web, teléfono, redes sociales u otro.                |
| **Asunto**              | De 5 a 150 caracteres, con puntuación básica.                                               |
| **Descripción**         | De 20 a 2000 caracteres; explica la situación. No puede estar vacía.                        |
| **Tipo de mascota**     | Perro o gato.                                                                               |
| **Campus relacionado**  | Selecciona una de las nueve sedes que aparecen en pantalla.                                 |

Si un dato no cumple las condiciones, el programa muestra un mensaje de error y solicita ese mismo campo nuevamente.

### Ejemplo de diligenciamiento

```text
Nombre completo: Camila Ejemplo
Numero de documento: 123456789
Telefono (10 digitos): 3001234567
Correo electronico: camila@example.com
Asunto (5 a 150 caracteres): Atencion de un perro
```

*Ejemplo de algunos campos del formulario.*

### 4.1. Confirmación y comprobante

Al completar el formulario, el sistema asigna un consecutivo independiente por tipo de PQRS (empieza en 1 y aumenta de uno en uno), registra la fecha y hora actuales, establece el estado **Registrada** y calcula la fecha máxima de respuesta sumando 30 días calendario. No es necesario ingresar estos datos manualmente.

```text
SOLICITUD REGISTRADA CORRECTAMENTE
Radicado: Petición 0001
Fecha maxima de respuesta: 31/12/2026 16:15:39
Comprobante TXT: data/Radicado_Peticion_0001.txt
```

*Ejemplo de confirmación del registro.*

El comprobante aparece en pantalla y se guarda en la carpeta `data`. Cada línea mide exactamente 120 caracteres y está enmarcada con los caracteres `+`, `-` y `|`. Incluye los datos del radicado (número, fecha de radicación, estado y fecha máxima de respuesta), los datos del solicitante, la clasificación y el asunto. Si no se escribió dirección, muestra **N/A**. No incluye la descripción detallada, que sí permanece en el archivo de datos.

Después de guardar, puedes registrar otra PQRS del mismo tipo (1), volver al menú principal (2) o salir de Huellitas (3).

## 5. Consultar PQRS

1. Selecciona la opción 2 del menú principal.

2. Escoge 1 para mostrar las solicitudes activas (Registrada o En proceso), o 2 para buscar por tipo y número de radicado. La opción 3 regresa al menú.

3. En la búsqueda individual, selecciona el tipo de PQRS y escribe el número de radicado, por ejemplo `1` o `0001`. El sistema muestra el comprobante con el estado actual. Si no existe, informa que no encontró el radicado.

```text
SOLICITUDES ACTIVAS (Registrada o En proceso)
Petición #1 - Registrada - Atencion de un perro - vence: 31/12/2026 16:15:39
Total activas: 1

Presiona ENTER para volver al menu...
```

*Ejemplo de consulta de solicitudes activas.*

Una solicitud solucionada ya no aparece en la lista de activas, pero puede consultarse individualmente. El tipo de PQRS es necesario porque diferentes tipos pueden tener el mismo número.

## 6. Registrar cambios de estado

1. Selecciona la opción 3 del menú principal, el tipo de PQRS y el número de radicado.

2. El programa muestra el estado actual y lo cambia automáticamente al siguiente. No se elige el nuevo estado de forma manual.

**Registrada → En proceso → Solucionada**

Para solucionar una solicitud recién registrada debes realizar dos cambios de estado. Al llegar a Solucionada se guarda la fecha y hora de respuesta. No es posible retroceder, saltar etapas ni modificar una solicitud solucionada.

```text
Numero de radicado: 0001
Estado actual: Registrada
Estado actualizado a: En proceso

Numero de radicado: 0001
Estado actual: En proceso
Estado actualizado a: Solucionada
```

*Ejemplo de dos cambios de estado consecutivos.*

El archivo de datos y el comprobante TXT se actualizan automáticamente en cada cambio.

## 7. Estadísticas

Selecciona la opción 4 del menú principal. El sistema calcula los indicadores con las solicitudes guardadas en los cuatro archivos de datos, los muestra en pantalla y los exporta al archivo `data/Estadisticas.txt`.

| **Indicador**              | **Interpretación**                                                                                                |
|----------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Tiempo de respuesta**    | Promedio de días calendario entre radicación y respuesta de las solicitudes solucionadas, redondeado a un entero. |
| **Cantidad por tipo**      | Número de peticiones, quejas, reclamos y sugerencias.                                                             |
| **Cantidad por mascota**   | Número de solicitudes relacionadas con perros y gatos.                                                            |
| **Cantidad por estado**    | Número de solicitudes registradas, en proceso y solucionadas.                                                     |
| **Radicados más antiguos** | Radicado o radicados con la fecha y hora de registro más antigua.                                                 |
| **Próximas a vencer**      | Solicitudes activas a las que les quedan de 0 a 5 días calendario. No incluye las ya vencidas.                    |

### 7.1. Ejemplo de resultados

```text
ESTADISTICA OBLIGATORIA: TIEMPO DE RESPUESTA
Promedio de dias de respuesta: 0
Solicitudes solucionadas tenidas en cuenta: 1

1. CANTIDAD POR TIPO DE PQRS
Petición: 1
Queja: 0
Reclamo: 0
Sugerencia: 0

2. CANTIDAD POR MASCOTA
Perro: 1
Gato: 0

3. CANTIDAD POR ESTADO
Registrada: 0
En proceso: 0
Solucionada: 1

4. RADICADOS MAS ANTIGUOS
Petición #1 - 01/12/2026 16:15:39

5. SOLICITUDES PROXIMAS A VENCER (0 A 5 DIAS)
No hay solicitudes proximas a vencer.

TOTAL DE REGISTROS: 1

Reporte exportado en data/Estadisticas.txt
```

*Ejemplo de estadísticas después de solucionar una petición.*

Si no existen registros, el programa lo informa. Si existen registros pero ninguno está solucionado, el promedio no se calcula. Los cinco días solo sirven para avisar que una solicitud está próxima a vencer; el plazo máximo de respuesta sigue siendo de 30 días calendario.

## 8. Salir y conservar los datos

Selecciona la opción 5 del menú principal para finalizar. La información permanece en los archivos TXT y estará disponible la próxima vez que abras el programa.

Los archivos `Peticion.txt`, `Queja.txt`, `Reclamo.txt` y `Sugerencia.txt` están en la carpeta `data`, junto con los comprobantes y el reporte de estadísticas. Evita borrar o editar manualmente estos archivos, pues podrías perder información o alterar los consecutivos.

## 9. Solución de problemas frecuentes

| **Situación**              | **Qué hacer**                                                                                 |
|----------------------------|-----------------------------------------------------------------------------------------------|
| **Python no se reconoce**  | Verifica la instalación y el intérprete seleccionado en Visual Studio Code.                   |
| **Error con `match`**      | Tu versión de Python es menor a 3.10. Instala una versión más reciente.                       |
| **Opción o dato inválido** | Lee el mensaje e ingresa un valor que cumpla las condiciones indicadas.                       |
| **Radicado no encontrado** | Comprueba el tipo de PQRS y el número del comprobante.                                        |
| **Error al guardar**       | Verifica que tengas permiso de escritura en la carpeta del proyecto. Si `data` no existe, el programa la crea. |
| **No hay PQRS activas**    | Puede que no existan solicitudes registradas o que todas estén solucionadas.                  |
