# SISER Tio Quijada - Backend

Este es el componente backend del sistema SISER (Sistema Integrado de Servicios y Reparaciones) para "Tio Quijada". Está diseñado siguiendo una arquitectura de tres capas para una clara separación de responsabilidades y mantenibilidad.

## 🚀 Tecnologías Utilizadas

*   **Python 3.9+**: Lenguaje de programación principal.
*   **Flask**: Microframework web para la construcción de la API REST.
*   **psycopg2-binary**: Adaptador de PostgreSQL para Python.
*   **PostgreSQL**: Base de datos relacional.
*   **Docker**: Para la contenerización de la aplicación y la base de datos.
*   **Docker Compose**: Para la orquestación de los servicios (backend y base de datos).

## 📂 Estructura del Proyecto

El proyecto sigue una arquitectura de tres capas, organizada dentro de la carpeta `src/`:

```
.
├── Dockerfile                  # Define cómo construir la imagen Docker del backend
├── docker-compose.yaml         # Orquestación de servicios (backend y DB)
├── main.py                     # Punto de entrada principal de la aplicación Flask
├── requirements.txt            # Dependencias de Python
├── .env                        # Variables de entorno (configuración de DB, etc.)
└── src/
    ├── api/                    # Capa de Presentación: Controladores y rutas de la API REST
    │   └── orders_controller.py# Ejemplo de controlador para órdenes
    ├── core/                   # Capa de Lógica de Negocio: Reglas de negocio, servicios, validaciones
    │   └── taller_servicio.py  # Lógica de negocio principal (citas, stock)
    ├── database/               # Capa de Acceso a Datos: Modelos de datos y lógica de interacción con la DB
    │   └── models.py           # Modelos de ejemplo (Vehiculo, Repuesto, OrdenTrabajo)
    └── utils/                  # Utilidades: Funciones genéricas, helpers
```

## ⚙️ Configuración y Ejecución

Sigue estos pasos para levantar y ejecutar el proyecto utilizando Docker Compose.

### Prerrequisitos

Asegúrate de tener instalado:
*   **Docker**: [Instalación de Docker](https://docs.docker.com/get-docker/)
*   **Docker Compose**: Generalmente viene incluido con Docker Desktop.

### 1. Variables de Entorno

El proyecto utiliza un archivo `.env` para gestionar las variables de entorno, especialmente las credenciales de la base de datos. Ya tienes un archivo `.env` configurado. Asegúrate de que contenga las siguientes variables (o ajusta según sea necesario):

```ini
# .env
POSTGRES_USER=siser_user
POSTGRES_PASSWORD=siser_password
POSTGRES_DB=siser_db
DATABASE_URL=postgresql://siser_user:siser_password@db:5432/siser_db
```

### 2. Construir y Levantar los Servicios

Desde la raíz del proyecto, ejecuta el siguiente comando para construir las imágenes de Docker y levantar los contenedores:

```bash
docker-compose up --build -d
```
*   `--build`: Reconstruye las imágenes de los servicios (necesario la primera vez o después de cambios en el `Dockerfile` o `requirements.txt`).
*   `-d`: Ejecuta los contenedores en modo "detached" (en segundo plano).

### 3. Verificar el Estado de los Contenedores

Puedes verificar que los servicios se estén ejecutando correctamente con:

```bash
docker-compose ps
```

Deberías ver `siser_db` y `siser_backend` en estado `Up`.

## 🌐 Uso de la API

Una vez que el backend esté en funcionamiento, la API estará disponible en `http://localhost:5000`.

### Endpoints de Ejemplo:

*   **Raíz de la API**:
    ```
    GET http://localhost:5000/
    ```
    Retornará: `Backend SISER Tio Quijada is running!`

*   **Ejemplo de Órdenes**:
    ```
    GET http://localhost:5000/api/orders
    ```
    Retornará un JSON de ejemplo: `[{"id": 1, "description": "Sample Order"}]`

## 🧪 Pruebas

Hay dos maneras de probar la aplicación:

### 1. Prueba Rápida de la Lógica (Sin Docker)

Este método ejecuta únicamente el archivo de la lógica de negocio para una verificación rápida.

Desde la raíz del proyecto, ejecuta:
```bash
python src/core/taller_servicio.py
```
Esto ejecutará el bloque de ejemplo dentro del archivo, mostrando en la consola el flujo de creación de una orden, uso de stock y cálculo de total.

### 2. Prueba Completa de la Aplicación (Con Docker y API)

Este método prueba la aplicación completa, interactuando con los endpoints de la API.

**A. Agendar una nueva cita:**
```bash
curl -X POST http://localhost:5000/api/agendar \
-H "Content-Type: application/json" \
-d '{
    "placa": "ABC-456",
    "marca": "Chevrolet",
    "modelo": "Spark",
    "anio": 2018,
    "propietario": "Maria Lopez",
    "descripcion": "Revisión de frenos"
}'
```
*   **Respuesta esperada:** `{"mensaje":"Cita agendada con éxito","orden_id":1,"estado":"Pendiente"}`

**B. Consultar el stock de un repuesto:**
```bash
curl http://localhost:5000/api/stock/pastillas_de_freno
```
*   **Respuesta esperada:** `{"repuesto":"pastillas_de_freno","stock":20}`

**C. Finalizar la orden y calcular el total (usando el `orden_id: 1` creado antes):**
```bash
curl -X POST http://localhost:5000/api/orden/1/total \
-H "Content-Type: application/json" \
-d '{
    "costo_mano_obra": 60.0,
    "repuestos_usados": [
        ["pastillas_de_freno", 4]
    ]
}'
```
*   **Respuesta esperada:** `{"mensaje":"Orden finalizada","orden_id":1,"costo_total":360.0}`

## 🛑 Detener los Servicios

Para detener y remover los contenedores (y las redes/volúmenes por defecto), ejecuta:

```bash
docker-compose down
```

Si quieres remover también los volúmenes de datos de PostgreSQL (lo que borrará los datos de la base de datos), usa:

```bash
docker-compose down -v
```

---

¡Con esto, tienes una base sólida para tu proyecto SISER!