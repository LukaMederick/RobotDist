# Robot Distribuidor Logístico Inteligente Basado en Visión Artificial

Aplicación FULL STACK moderna y profesional capaz de utilizar la cámara de una laptop para detectar objetos logísticos mediante Inteligencia Artificial (YOLOv8) y clasificarlos automáticamente en zonas predefinidas.

## 🚀 Arquitectura

El proyecto sigue una arquitectura cliente-servidor desacoplada:

*   **Frontend**: Angular 20 Standalone, TailwindCSS, TypeScript. Interfaz de usuario tipo Dashboard moderno y dinámico con consumo de APIs REST.
*   **Backend**: FastAPI, Python, Uvicorn. Exposición de servicios de detección e historial.
*   **Inteligencia Artificial**: YOLOv8n (Ultralytics), OpenCV. Procesamiento de frames en tiempo real y detección de clases logísticas.

## 🛠️ Tecnologías

*   Angular (v18/20 Standalone)
*   TailwindCSS para diseño responsivo y moderno
*   RxJS / Angular Signals
*   FastAPI & Python 3.12+
*   OpenCV Headless
*   YOLOv8 (Ultralytics)

## 📦 Clasificación Logística

El sistema detecta objetos en tiempo real y los asigna automáticamente a una zona:

*   **Laptop** → Zona A1
*   **Mouse** → Zona A2
*   **Keyboard** → Zona A3
*   **Cell Phone** → Zona A4
*   **Monitor** → Zona A5
*   **Bottle** → Zona A6

## ⚙️ Instalación y Ejecución

### 1. Backend (FastAPI + YOLOv8)

Abre una terminal y navega al directorio `backend`:

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el servidor backend
uvicorn app.main:app --reload
```
*El backend estará disponible en `http://localhost:8000` y Swagger en `http://localhost:8000/docs`.*

### 2. Frontend (Angular)

Abre otra terminal y navega al directorio `frontend`:

```bash
cd frontend

# Instalar dependencias de Node
npm install

# Iniciar servidor de desarrollo
ng serve -o
```
*El frontend se abrirá automáticamente en `http://localhost:4200`.*

## 🌟 Funcionalidades

1.  **Dashboard General**: Visualización de estadísticas en tiempo real y totales de objetos procesados y clasificados.
2.  **Cámara en Vivo**: Integración con la webcam del dispositivo para capturar frames y enviarlos a la API para su análisis por YOLOv8.
3.  **Historial de Clasificación**: Tabla con el registro completo de todas las clasificaciones, nivel de confianza y fechas.

---
*Desarrollado como proyecto de grado/seminario para automatización logística mediante IA.*
