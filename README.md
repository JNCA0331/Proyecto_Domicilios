# 🚚 Plataforma de Gestión de Domicilios

Aplicación de escritorio desarrollada en **Python y Flet**, orientada a la administración y gestión de solicitudes de domicilios, asignación automática de domiciliarios y seguimiento de entregas.

La plataforma contempla tres roles de usuario: **administrador, restaurante y domiciliario**. Cada uno dispone de una interfaz con funcionalidades específicas según sus permisos.

El repositorio también incluye un módulo independiente desarrollado para **ESP32 con MicroPython**, organizado en archivos y clases. Actualmente, este módulo se ejecuta y prueba de manera independiente en **Wokwi**; todavía no existe comunicación entre la simulación y la aplicación de escritorio.

---

## 📑 Tabla de contenido

- [Objetivo del proyecto](#-objetivo-del-proyecto)
- [Tecnologías utilizadas](#-tecnologías-utilizadas)
- [Arquitectura general](#-arquitectura-general)
- [Tipos de usuarios](#-tipos-de-usuarios)
- [Sistema de asignación automática](#-sistema-de-asignación-automática)
- [Gestión financiera](#-gestión-financiera)
- [Módulo ESP32](#-módulo-esp32)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Instalación y ejecución](#-instalación-y-ejecución)
- [Estado del proyecto](#-estado-del-proyecto)
- [Posibles mejoras](#-posibles-mejoras)
- [Desarrollado por](#-desarrollado-por)

---

## 🎯 Objetivo del proyecto

Desarrollar una plataforma que facilite la gestión de domicilios mediante la automatización de procesos como la asignación de solicitudes, el control de entregas, la administración de usuarios y el registro de pagos.

Como complemento académico, se desarrolla un módulo con ESP32 que utiliza un sensor ultrasónico, indicadores LED, un botón y una pantalla OLED para representar la detección y confirmación de pedidos.

---

## ⚙️ Tecnologías utilizadas

| Tecnología | Uso dentro del proyecto |
|---|---|
| **Python** | Lenguaje principal de la aplicación de escritorio. |
| **Flet** | Desarrollo de la interfaz gráfica. |
| **SQLite** | Almacenamiento local de información. |
| **Programación orientada a objetos (POO)** | Organización del software mediante clases y objetos. |
| **MicroPython** | Programación del módulo ESP32. |
| **ESP32** | Control de los componentes electrónicos en la simulación. |
| **Wokwi** | Simulación del circuito y del programa del ESP32. |
| **Git y GitHub** | Control de versiones y gestión del repositorio. |

---

## 🏗️ Arquitectura general

La solución se organiza en dos módulos independientes:

1. **Plataforma de domicilios:** aplicación Python/Flet que gestiona usuarios, solicitudes, asignaciones y pagos.
2. **Módulo ESP32:** programa MicroPython que se ejecuta en la simulación Wokwi y representa la detección y confirmación local de un pedido.

La comunicación entre ambos módulos **no está implementada actualmente**. Se plantea como una posible mejora futura.

```mermaid
flowchart TB
    subgraph APP["Plataforma de domicilios · Python + Flet"]
        UI["Interfaces por rol"]
        AUTH["Autenticación y control de acceso"]
        LOGIC["Lógica de solicitudes, asignaciones y pagos"]
        DB[("Base de datos SQLite")]
        UI --> AUTH
        AUTH --> LOGIC
        LOGIC <--> DB
    end

    subgraph IOT["Módulo electrónico · MicroPython"]
        MAIN["main.py"]
        SYS["SistemaDomicilios"]
        SENSOR["Sensor ultrasónico"]
        CONTROL["Botón y LEDs"]
        OLED["Pantalla OLED"]
        MAIN --> SYS
        SYS --> SENSOR
        SYS --> CONTROL
        SYS --> OLED
    end

    APP -. "Integración propuesta; no implementada" .- IOT
```

---

## 👥 Tipos de usuarios

### 1. Administrador

- Crear y administrar cuentas de restaurantes.
- Registrar y gestionar domiciliarios.
- Supervisar las solicitudes de domicilios.
- Consultar asignaciones y entregas.
- Gestionar pagos y comisiones.
- Configurar el porcentaje de comisión de la plataforma.

### 2. Restaurante

- Registrar solicitudes de domicilios.
- Ingresar los datos del destinatario.
- Consultar el estado de las solicitudes.
- Visualizar el domiciliario asignado.
- Consultar el historial de solicitudes.
- Gestionar la información relacionada con los pagos.

### 3. Domiciliario

- Activar y desactivar su disponibilidad.
- Recibir solicitudes automáticamente.
- Aceptar o rechazar asignaciones.
- Consultar la información de las entregas.
- Actualizar el estado de los domicilios.
- Consultar su historial de entregas.

### Relación entre los actores y la plataforma

```mermaid
flowchart LR
    A["Administrador"] --> P["Plataforma de domicilios"]
    R["Restaurante"] --> P
    D["Domiciliario"] --> P
    P --> DB[("SQLite")]
    A -. "Administra usuarios, pagos y comisiones" .-> P
    R -. "Registra y consulta solicitudes" .-> P
    D -. "Gestiona disponibilidad y entregas" .-> P
```

---

## 🔄 Sistema de asignación automática

La plataforma implementa un sistema de asignación basado en una cola de domiciliarios disponibles.

Su funcionamiento es el siguiente:

1. Se registra una nueva solicitud de domicilio.
2. El sistema identifica los domiciliarios disponibles.
3. Se selecciona el domiciliario que lleva más tiempo en la cola.
4. El domiciliario dispone de **30 segundos** para aceptar la solicitud.
5. Si rechaza o no responde dentro del tiempo establecido, el sistema busca otro domiciliario.
6. Si no hay domiciliarios disponibles, la solicitud queda pendiente.

Cada domiciliario puede tener hasta **dos entregas activas simultáneamente**.

### Diagrama del proceso de asignación

```mermaid
flowchart TD
    INICIO(["Nueva solicitud"]) --> BUSCAR["Consultar cola de domiciliarios"]
    BUSCAR --> HAY{"¿Hay domiciliarios disponibles?"}
    HAY -- "No" --> PEND["Dejar solicitud pendiente"]
    HAY -- "Sí" --> ELEGIR["Seleccionar el primero de la cola"]
    ELEGIR --> OFRECER["Enviar solicitud al domiciliario"]
    OFRECER --> TIEMPO["Esperar respuesta: máximo 30 segundos"]
    TIEMPO --> RESP{"¿Acepta la solicitud?"}
    RESP -- "Sí" --> CUPO{"¿Tiene menos de 2 entregas activas?"}
    CUPO -- "Sí" --> ASIGNAR["Confirmar asignación"]
    CUPO -- "No" --> SIGUIENTE["Buscar otro domiciliario"]
    RESP -- "No o sin respuesta" --> SIGUIENTE
    SIGUIENTE --> BUSCAR
    ASIGNAR --> FIN(["Solicitud asignada"])
    PEND --> FINP(["Pendiente de asignación"])
```

---

## 💰 Gestión financiera

La plataforma contempla un sistema de gestión financiera que permite:

- Registrar los pagos asociados a las entregas.
- Calcular las comisiones de la plataforma.
- Consultar los valores correspondientes al domiciliario.
- Administrar el porcentaje de comisión.

El porcentaje inicial de comisión es del **20 %**, con posibilidad de reducirse hasta un mínimo del **10 %** mediante la gestión del administrador.

### Representación del cálculo de comisión

```mermaid
flowchart TD
    P["Pago registrado por el domicilio"] --> C["Aplicar porcentaje de comisión configurado"]
    C --> PL["Calcular valor correspondiente a la plataforma"]
    C --> DO["Calcular valor correspondiente al domiciliario"]
    PL --> R["Guardar y consultar registro"]
    DO --> R
```

> El porcentaje efectivo depende de la configuración realizada por el administrador. El diagrama representa el flujo conceptual del cálculo.

---

## 📡 Módulo ESP32

El repositorio incorpora un módulo independiente desarrollado con **MicroPython** y organizado mediante programación orientada a objetos.

Su simulación en Wokwi utiliza los siguientes componentes:

| Componente | Pin del ESP32 | Función |
|---|---:|---|
| HC-SR04 TRIG | GPIO 5 | Generar el pulso de medición. |
| HC-SR04 ECHO | GPIO 18 | Recibir el pulso de retorno. |
| LED verde | GPIO 2 | Indicar pedido confirmado. |
| LED rojo | GPIO 4 | Indicar espera o pedido pendiente. |
| Botón | GPIO 15 | Confirmar el pedido. |
| OLED SDA | GPIO 21 | Comunicación I2C de datos. |
| OLED SCL | GPIO 22 | Comunicación I2C de reloj. |

### Funcionamiento de la simulación

- **ESPERANDO:** no se detecta un objeto dentro del umbral; el LED rojo permanece encendido.
- **PENDIENTE:** el sensor detecta un objeto a 15 cm o menos; el sistema espera la confirmación mediante el botón.
- **CONFIRMADO:** al presionar el botón, aumenta el contador local, se enciende el LED verde y la pantalla muestra el número del pedido.
- **REGRESO A ESPERANDO:** cuando el objeto se aleja a más de 20 cm, el sistema vuelve al estado inicial.

El número mostrado por la pantalla es un **contador local de la simulación**. No corresponde a un identificador de solicitud de la base de datos de la plataforma.

### Diagrama de estados del ESP32

```mermaid
stateDiagram-v2
    [*] --> ESPERANDO
    ESPERANDO --> PENDIENTE: Objeto detectado a 15 cm o menos
    PENDIENTE --> CONFIRMADO: Pulsación del botón
    PENDIENTE --> ESPERANDO: Objeto se retira a más de 20 cm
    CONFIRMADO --> ESPERANDO: Objeto se retira a más de 20 cm
    ESPERANDO --> ESPERANDO: Sin detección
```

### Organización del código ESP32

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Crea el objeto del sistema e inicia su ejecución. |
| `sistema.py` | Coordina los componentes y administra los estados del pedido. |
| `sensor.py` | Contiene la clase `SensorUltrasonico`, encargada de medir la distancia. |
| `leds.py` | Contiene la clase `IndicadoresLED`, encargada de controlar los LED. |
| `pantalla.py` | Contiene la clase `PantallaOLED`, encargada de mostrar el número y el estado. |
| `ssd1306.py` | Controlador de la pantalla OLED SSD1306. |

### Diagrama de clases del módulo ESP32

```mermaid
classDiagram
    class SistemaDomicilios {
        -sensor: SensorUltrasonico
        -leds: IndicadoresLED
        -pantalla: PantallaOLED
        -boton
        -numero_pedido
        -pedido_detectado
        -pedido_confirmado
        +ejecutar()
    }

    class SensorUltrasonico {
        -trig
        -echo
        +medir_distancia()
    }

    class IndicadoresLED {
        -verde
        -rojo
        +esperando()
        +pendiente()
        +confirmado()
    }

    class PantallaOLED {
        -pantalla
        +mostrar(numero, estado)
    }

    SistemaDomicilios *-- SensorUltrasonico
    SistemaDomicilios *-- IndicadoresLED
    SistemaDomicilios *-- PantallaOLED
```
url wokwi:https://wokwi.com/projects/new/micropython-esp32
---

## 📁 Estructura del proyecto

La estructura general del repositorio es la siguiente. Algunos archivos internos pueden variar según la versión actual del proyecto.

```text
Proyecto_Domicilios/
│
├── main.py
│
├── interfaz/
│   ├── __init__.py
│   ├── login.py
│   ├── administrador.py
│   ├── restaurante.py
│   └── domiciliario.py
│
├── modelos/
│   ├── __init__.py
│   └── usuario.py
│
├── logica/
│   ├── __init__.py
│   └── autenticacion.py
│
├── recursos/
│   └── logo.png
│
├── esp32/
│   ├── main.py
│   ├── sistema.py
│   ├── sensor.py
│   ├── leds.py
│   ├── pantalla.py
│   └── ssd1306.py
│
└── usuarios.db
```

### Organización del código

- **`main.py`:** punto de entrada de la aplicación de escritorio.
- **`interfaz/`:** contiene las interfaces gráficas de cada tipo de usuario.
- **`modelos/`:** contiene las clases y modelos del sistema.
- **`logica/`:** contiene los procesos y operaciones principales de la plataforma.
- **`recursos/`:** almacena los elementos gráficos utilizados por la aplicación.
- **`esp32/`:** contiene el código MicroPython modularizado para el ESP32.
- **`usuarios.db`:** base de datos SQLite utilizada por la plataforma.

### Relación entre los módulos

```mermaid
flowchart TB
    ROOT["Proyecto_Domicilios"]
    ROOT --> MAIN["main.py · Aplicación Flet"]
    ROOT --> UI["interfaz/"]
    ROOT --> MOD["modelos/"]
    ROOT --> LOG["logica/"]
    ROOT --> RES["recursos/"]
    ROOT --> DB["usuarios.db · SQLite"]
    ROOT --> ESP["esp32/ · MicroPython"]
    ESP --> EMAIN["main.py"]
    ESP --> SYS["sistema.py"]
    ESP --> SENS["sensor.py"]
    ESP --> LED["leds.py"]
    ESP --> OLED["pantalla.py"]
    ESP --> DRIVER["ssd1306.py"]
```

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/JNCA0331/Proyecto_Domicilios.git
```

### 2. Ingresar a la carpeta

```bash
cd Proyecto_Domicilios
```

### 3. Crear un entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```bash
.venv\Scripts\activate
```

### 4. Instalar Flet

```bash
pip install flet
```

> Si el proyecto incorpora otras dependencias, también deben instalarse en el entorno virtual. Se recomienda mantenerlas registradas en un archivo `requirements.txt`.

### 5. Ejecutar la aplicación de escritorio

```bash
python main.py
```

### 6. Ejecutar la simulación ESP32

El módulo ESP32 se ejecuta de manera independiente en Wokwi:

1. Abrir el proyecto de ESP32 en Wokwi.
2. Verificar que estén disponibles `main.py`, `sistema.py`, `sensor.py`, `leds.py`, `pantalla.py` y `ssd1306.py`.
3. Iniciar la simulación.
4. Probar la detección del objeto y la confirmación con el botón.

**Importante:** ejecutar `python main.py` desde la terminal de Windows inicia la aplicación Flet, no el programa MicroPython del ESP32.

---

## 📌 Estado del proyecto

### Plataforma Python/Flet

- Inicio de sesión y diferenciación de roles.
- Interfaces independientes para administrador, restaurante y domiciliario.
- Registro y consulta de solicitudes.
- Asignación automática de domiciliarios.
- Cola de disponibilidad.
- Aceptación y rechazo de solicitudes con límite de tiempo.
- Control de entregas activas.
- Gestión de pagos y comisiones.

### Módulo ESP32 en Wokwi

- Programa desarrollado en MicroPython.
- Código organizado en módulos y clases.
- Lectura del sensor ultrasónico HC-SR04.
- Indicadores LED para los estados del pedido.
- Confirmación mediante botón.
- Visualización del número y estado en pantalla OLED.
- Simulación funcional en Wokwi.

### Estado de integración

La plataforma Flet y el módulo ESP32 funcionan actualmente **por separado**. No se ha implementado comunicación entre ellos ni transferencia automática de solicitudes.

---

## 🔮 Posibles mejoras

Las siguientes propuestas corresponden a ampliaciones futuras. No representan funcionalidades que ya estén implementadas.

### 1. Integración de la plataforma con ESP32 mediante Wokwi

Se propone desarrollar una comunicación entre la simulación del ESP32 en Wokwi y la plataforma de domicilios. Para ello, se podría implementar un mecanismo de intercambio de datos mediante una API HTTP, de modo que los eventos detectados por el ESP32 puedan ser recibidos y procesados por la aplicación.

#### Arquitectura propuesta

```mermaid
flowchart TB
    subgraph W["Wokwi · Simulación ESP32"]
        HC["Sensor HC-SR04"]
        BTN["Botón de confirmación"]
        ESP["ESP32 · MicroPython"]
        HC --> ESP
        BTN --> ESP
    end

    ESP -- "Evento de detección / confirmación" --> API["API de comunicación HTTP"]
    API --> BACK["Lógica de recepción en Python"]
    BACK --> DB[("SQLite")]
    DB --> FLET["Plataforma Flet"]
    FLET --> ADMIN["Administrador"]
    FLET --> REST["Restaurante"]

    classDef future stroke-dasharray: 5 5
    class API,BACK future
```

**Flujo de funcionamiento esperado:**

1. El sensor del ESP32 detectaría un objeto que representa un pedido.
2. El ESP32 generaría un evento con el estado correspondiente.
3. Mediante una conexión de red simulada, Wokwi enviaría el evento a una API.
4. La API recibiría y validaría la información.
5. La lógica de Python procesaría el evento y, según las reglas del sistema, podría registrar una solicitud en SQLite.
6. La plataforma Flet mostraría la información recibida a los usuarios autorizados.

#### Justificación técnica

Esta integración permitiría explorar la comunicación entre sistemas embebidos y aplicaciones de escritorio, aplicando conceptos de Internet de las Cosas (IoT), redes y desarrollo de software.

Además, podría aportar los siguientes beneficios:

- **Automatización:** reducir la necesidad de registrar manualmente determinados eventos.
- **Intercambio de información:** permitir que los eventos generados por un dispositivo electrónico lleguen a la plataforma.
- **Trazabilidad:** relacionar los eventos de detección y confirmación con los registros de solicitudes.
- **Escalabilidad:** establecer una base para incorporar sensores o dispositivos adicionales.
- **Formación interdisciplinaria:** integrar conocimientos de electrónica, programación, bases de datos y comunicaciones.

> **Alcance de la propuesta:** Wokwi se utilizaría inicialmente como entorno de simulación y pruebas. La integración requeriría desarrollar y probar la API, el mecanismo de comunicación, la validación de datos y la correspondencia entre eventos del ESP32 e identificadores reales de solicitudes. El contador local del ESP32 no debe asumirse como identificador de la base de datos.

### 2. Notificaciones en tiempo real

Implementar notificaciones para informar a los domiciliarios sobre nuevas solicitudes, cambios de estado y vencimiento del tiempo de aceptación.

### 3. Reportes administrativos

Incorporar reportes gráficos sobre cantidad de domicilios, pagos, comisiones, tiempos de asignación y actividad de los domiciliarios.

### 4. Seguimiento de entregas

Ampliar el seguimiento de cada solicitud mediante estados y registros cronológicos de los cambios realizados.

### 5. Persistencia y auditoría de eventos IoT

En una futura integración, almacenar los eventos enviados por los dispositivos, su fecha de recepción, su estado de procesamiento y la solicitud relacionada. Esto permitiría consultar el historial y detectar eventos duplicados o fallidos.

---

## 🧩 Diagramas incluidos

Este README utiliza diagramas **Mermaid**, que GitHub puede representar directamente en archivos Markdown compatibles.

Los diagramas documentan:

- Arquitectura general.
- Relación entre actores y plataforma.
- Flujo de asignación automática.
- Proceso conceptual de gestión financiera.
- Estados del ESP32.
- Clases del módulo ESP32.
- Estructura de carpetas.
- Arquitectura futura de integración ESP32–Wokwi–plataforma.

---

## 👨‍💻 Desarrollado por

Proyecto académico enfocado en la automatización y gestión de servicios de domicilios, con aplicación de programación orientada a objetos, desarrollo de interfaces gráficas, bases de datos y simulación de sistemas electrónicos.

**Desarrollado con Python, Flet, SQLite y MicroPython.**
