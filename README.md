# Automatización de Notificaciones — Dirección de Vivienda

## 1. Descripción del proyecto

El proyecto consiste en desarrollar una aplicación web destinada a automatizar el proceso de generación de notificaciones de la Dirección de Vivienda, dirigidas a personas que presentan cuotas impagas correspondientes a un plan de regularización.

Actualmente, esta tarea se realiza de manera manual y demanda una cantidad considerable de tiempo operativo. El proceso involucra aproximadamente a **250 personas en situación de mora por mes**, aunque esta cantidad puede variar según el período.

La solución propuesta consiste en desarrollar una aplicación web utilizando **Python**, que permita cargar un listado de clientes deudores mediante un archivo en formato CSV. A partir de la información proporcionada, el sistema realizará un procesamiento automático de los datos y generará un documento PDF consolidado, que contendrá todas las notificaciones correspondientes, listas para su posterior envío o impresión.

El objetivo principal es optimizar los tiempos de gestión, reducir las tareas manuales, minimizar posibles errores en la generación de las notificaciones y agilizar el proceso de comunicación con los clientes que se encuentran en situación de mora.

---

## 2. Objetivos del proyecto

### Objetivo general

Desarrollar una aplicación web que permita automatizar la generación de notificaciones destinadas a personas que presentan cuotas impagas, optimizando el proceso administrativo de la Dirección de Vivienda.

### Objetivos específicos

- Automatizar el procesamiento de los listados de personas en situación de mora.
- Permitir la carga de archivos CSV mediante una interfaz web.
- Validar y visualizar previamente la información cargada.
- Estandarizar el tratamiento de los datos mediante un formato predefinido.
- Generar automáticamente las notificaciones individuales de cada persona.
- Consolidar todas las notificaciones en un único documento PDF.
- Facilitar la descarga y el almacenamiento del documento generado.
- Reducir los tiempos operativos y minimizar los errores asociados a los procesos manuales.

---

## 3. Funcionalidad de la aplicación

La aplicación contará con una página de inicio en la que se presentará una breve descripción del proyecto y su finalidad. Desde allí, el usuario podrá acceder, mediante un botón, a la sección destinada a la generación de notificaciones.

### 3.1. Página de inicio

La pantalla principal tendrá como finalidad presentar la herramienta y explicar brevemente su funcionamiento. Desde esta sección se podrá acceder al módulo de generación de notificaciones.

### 3.2. Carga de archivos CSV

En la segunda pantalla se encontrará un formulario que permitirá cargar un archivo en formato CSV.

Este archivo tendrá siempre las mismas columnas y estructura, ya que se utilizará un formato predefinido para garantizar la uniformidad de los datos y facilitar su procesamiento.

### 3.3. Validación y vista previa de los datos

Una vez cargado el archivo, la aplicación realizará una validación inicial y mostrará una vista previa (*preview*) de la información contenida en el CSV.

Esto permitirá al usuario verificar los registros y comprobar que los datos se hayan cargado correctamente antes de continuar con el proceso.

### 3.4. Generación de notificaciones

Si la información es correcta, el usuario podrá ejecutar la opción de generar notificaciones.

Al realizar esta acción, la aplicación procesará automáticamente los registros del archivo CSV y generará las notificaciones correspondientes a cada persona que se encuentre en situación de mora.

### 3.5. Generación y descarga del PDF

Finalmente, el sistema producirá un único archivo PDF consolidado con todas las notificaciones generadas.

El documento podrá guardarse en la ubicación que el usuario desee dentro de su equipo, para su posterior envío o impresión.

De esta manera, se busca centralizar el procedimiento en una única herramienta, simplificar las tareas operativas y reducir considerablemente el tiempo necesario para generar las notificaciones mensuales.

---

## 4. Tecnologías utilizadas

Para el desarrollo de la aplicación se utilizan las siguientes tecnologías y herramientas:

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje principal de programación. |
| FastAPI | Desarrollo del backend y gestión de rutas. |
| HTML | Estructura de las páginas web. |
| Jinja2 | Generación dinámica de páginas y visualización de datos. |
| Pandas | Lectura, procesamiento y manipulación de archivos CSV. |
| JSON | Almacenamiento de los datos procesados. |
| FPDF | Generación de documentos PDF. |
| Uvicorn | Servidor ASGI para ejecutar la aplicación. |
| Git y GitHub | Control de versiones y alojamiento del repositorio. |
| Visual Studio Code | Entorno de desarrollo. |

---

# 5. Guía de instalación

A continuación, se explican los pasos necesarios para descargar, instalar y ejecutar la aplicación en un equipo local.

## 5.1. Descargar e instalar Python

Descargar e instalar Python desde su sitio web oficial:

https://www.python.org/downloads/

Durante la instalación en Windows, se recomienda marcar la opción **Add Python to PATH** para poder ejecutar Python desde la terminal.

## 5.2. Verificar la instalación de Python

Para comprobar que Python se instaló correctamente, abrir una terminal (CMD, PowerShell o Bash) y ejecutar:

```bash
python --version
```

Si la instalación fue correcta, aparecerá una versión de Python, por ejemplo:

```bash
Python 3.x.x
```

En caso de que Python ya esté instalado, no es necesario volver a instalarlo.

## 5.3. Instalar Visual Studio Code

Descargar e instalar Visual Studio Code desde su sitio web oficial:

https://code.visualstudio.com/

Este programa permitirá abrir, editar y ejecutar el código fuente del proyecto.

## 5.4. Descargar el proyecto desde GitHub

El código fuente se encuentra alojado en el siguiente repositorio:

**Repositorio:**  
https://github.com/Aghuz2021/app_automatizacion_de_notificaciones

Para descargarlo, abrir una terminal y ubicarse en la carpeta donde se desea guardar el proyecto. Por ejemplo:

```bash
cd Desktop
```

Luego, clonar el repositorio:

```bash
git clone https://github.com/Aghuz2021/app_automatizacion_de_notificaciones.git
```

Ingresar a la carpeta del proyecto:

```bash
cd app_automatizacion_de_notificaciones
```

## 5.5. Crear el entorno virtual de Python (venv)

Se recomienda crear un entorno virtual para mantener aisladas las dependencias del proyecto y evitar conflictos con otras aplicaciones de Python instaladas en el equipo.

Ejecutar:

```bash
python -m venv venv
```

Esto creará una carpeta llamada `venv` dentro de la raíz del proyecto.

## 5.6. Activar el entorno virtual

La activación depende del sistema operativo y de la terminal utilizada.

**Windows (CMD):**

```bash
venv\Scripts\activate
```

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Si se activó correctamente, aparecerá `(venv)` al comienzo de la línea de comandos.

## 5.7. Instalar las dependencias

Con el entorno virtual activado, actualizar pip:

```bash
python -m pip install --upgrade pip
```

Luego, instalar todas las librerías necesarias utilizando el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

Este archivo contiene las dependencias necesarias para ejecutar la aplicación.

## 5.8. Ejecutar la aplicación

Desde la carpeta raíz del proyecto y con el entorno virtual activado, ejecutar:

```bash
uvicorn backend.main:app --reload
```

Si todo funciona correctamente, la terminal mostrará un mensaje similar a:

```text
Application startup complete.
```

Abrir el siguiente enlace en el navegador:

http://127.0.0.1:8000

Se visualizará la página de inicio de la aplicación correspondiente a la Dirección de Vivienda.

**Importante:** Para detener el servidor local, presionar `CTRL + C` en la terminal.

---

# 6. Desarrollo de la aplicación

## 6.1. Arquitectura general

La estructura principal del proyecto se divide en dos grandes componentes:

- **Frontend:** contiene las interfaces visuales con las que interactúa el usuario.
- **Backend:** se encarga del procesamiento de los datos, la lógica de la aplicación, la generación de notificaciones y el almacenamiento de los archivos.

Esta separación permite organizar el código, facilitar su mantenimiento y distribuir las responsabilidades de cada componente.

## 6.2. Estructura de carpetas del proyecto

La organización general del proyecto es la siguiente:

```text
app_automatizacion_de_notificaciones/
│
├── backend/
│   │
│   ├── data/
│   │   ├── [archivo_crudo.csv]
│   │   │
│   │   └── gold/
│   │       └── [YYYY-MM-DD]/
│   │           ├── [archivo_limpio.csv]
│   │           ├── [archivo_limpio.json]
│   │           └── [archivo_notificaciones.pdf]
│   │
│   ├── pipeline/
│   │   ├── limpieza.py
│   │   ├── modelado.py
│   │   └── notificaciones.py
│   │
│   └── main.py
│
├── frontend/
│   ├── inicio.html
│   └── index.html
│
├── requirements.txt
│
└── README.md
```

## 6.3. Descripción de los principales componentes

### Backend

Es el componente encargado de ejecutar la lógica de la aplicación y procesar la información recibida desde el frontend.

**`main.py`**

Es el archivo principal de la aplicación. Se encarga de iniciar FastAPI, definir las rutas y gestionar la comunicación entre las interfaces y los procesos del backend.

**Carpeta `pipeline/`**

Contiene los módulos encargados de las diferentes etapas del procesamiento de los datos:

- **`limpieza.py`:** realiza la limpieza y preparación de los datos provenientes del archivo CSV.
- **`modelado.py`:** se encarga de organizar y estructurar la información procesada.
- **`notificaciones.py`:** contiene la lógica necesaria para generar las notificaciones y producir el documento PDF.

### Frontend

Contiene las páginas HTML que conforman la interfaz de usuario.

- **`inicio.html`:** presenta la página principal y la descripción de la aplicación.
- **`index.html`:** contiene la interfaz destinada a la carga de archivos, visualización de los datos y generación de notificaciones.

### Carpeta `data/`

Se utiliza para almacenar los archivos que intervienen durante el procesamiento.

- **Archivo crudo:** contiene los datos originales provenientes del CSV cargado por el usuario.
- **Carpeta `gold/`:** almacena los datos procesados y los documentos generados por la aplicación.

Dentro de esta carpeta se organizan los resultados por fecha de procesamiento, permitiendo conservar los archivos correspondientes a cada ejecución.

Los archivos generados son:

- **CSV limpio:** contiene los datos después del proceso de limpieza.
- **JSON limpio:** almacena la información estructurada para su posterior utilización.
- **PDF de notificaciones:** contiene todas las notificaciones individuales consolidadas en un único documento.

### Archivo `requirements.txt`

Contiene el listado de librerías y dependencias necesarias para instalar y ejecutar el proyecto.

---

# 7. Flujo general de funcionamiento

El funcionamiento de la aplicación sigue una secuencia de procesamiento que comienza con la carga del archivo CSV y finaliza con la generación del documento PDF.

1. El usuario ingresa a la aplicación web.
2. Accede al módulo de generación de notificaciones.
3. Carga el archivo CSV con el listado de personas en situación de mora.
4. El backend recibe el archivo y realiza una validación inicial.
5. Se procesan y limpian los datos recibidos.
6. La información procesada se organiza y almacena en los formatos correspondientes.
7. El usuario visualiza una vista previa de los registros.
8. Una vez verificada la información, ejecuta la generación de notificaciones.
9. El sistema genera un PDF consolidado con las notificaciones correspondientes.
10. El usuario guarda el documento en la ubicación que desee para su posterior envío o impresión.

---

# 8. Resultado esperado

El resultado final es una aplicación web que permite transformar un proceso administrativo manual en un procedimiento automatizado.

A partir de un archivo CSV con los datos de las personas en situación de mora, el sistema procesa la información y genera automáticamente un único documento PDF que contiene todas las notificaciones correspondientes.

De esta manera, la Dirección de Vivienda dispone de una herramienta que permite:

- Reducir los tiempos de trabajo administrativo.
- Automatizar tareas repetitivas.
- Disminuir posibles errores humanos.
- Mantener un formato uniforme en las notificaciones.
- Centralizar los archivos generados.
- Facilitar la gestión y el seguimiento de los procesos mensuales.

---

# 9. Autoría

**Proyecto:** Automatización de Notificaciones — Dirección de Vivienda.

**Desarrollo:** Proyecto de aplicación web desarrollado en Python.

**Repositorio GitHub:**  
https://github.com/Aghuz2021/app_automatizacion_de_notificaciones

