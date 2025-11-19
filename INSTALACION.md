# 📦 Guía de Instalación y Configuración

## 🚀 Instalación Rápida

### Opción 1: Usando pip

```bash
# Instalar todas las dependencias
pip install mediapipe opencv-python numpy matplotlib pillow
```

### Opción 2: Usando requirements.txt

```bash
# Clonar/descargar el proyecto
git clone <tu-repositorio>
cd pose_detection

# Instalar dependencias
pip install -r requirements.txt
```

### Opción 3: Usando UV (recomendado para desarrollo)

```bash
# Instalar UV si no lo tienes
curl -LsSf https://astral.sh/uv/install.sh | sh

# Instalar dependencias
uv pip install mediapipe opencv-python numpy matplotlib pillow
```

## 🐍 Requisitos del Sistema

### Python
- **Versión mínima**: Python 3.8
- **Versión recomendada**: Python 3.9 - 3.11
- **Versión probada**: Python 3.12.5

### Sistema Operativo
- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 18.04+, Debian 10+, etc.)

### Hardware
- **Mínimo**: 
  - CPU: Procesador moderno (2+ núcleos)
  - RAM: 4 GB
  - Espacio en disco: 500 MB
  
- **Recomendado**:
  - CPU: Procesador multi-core (4+ núcleos)
  - RAM: 8 GB o más
  - GPU: Opcional (no requerida pero mejora rendimiento)

## 📋 Verificación de Instalación

### 1. Verificar Python

```bash
python --version
# Debe mostrar: Python 3.8.x o superior
```

### 2. Verificar Dependencias

Crea un archivo `test_installation.py`:

```python
import sys

print("Verificando instalación...")
print(f"Python: {sys.version}")

try:
    import mediapipe
    print(f"✓ MediaPipe: {mediapipe.__version__}")
except ImportError as e:
    print(f"✗ MediaPipe: No instalado - {e}")

try:
    import cv2
    print(f"✓ OpenCV: {cv2.__version__}")
except ImportError as e:
    print(f"✗ OpenCV: No instalado - {e}")

try:
    import numpy
    print(f"✓ NumPy: {numpy.__version__}")
except ImportError as e:
    print(f"✗ NumPy: No instalado - {e}")

try:
    import matplotlib
    print(f"✓ Matplotlib: {matplotlib.__version__}")
except ImportError as e:
    print(f"✗ Matplotlib: No instalado - {e}")

try:
    import PIL
    print(f"✓ Pillow: {PIL.__version__}")
except ImportError as e:
    print(f"✗ Pillow: No instalado - {e}")

print("\n¡Instalación completa!")
```

Ejecutar:

```bash
python test_installation.py
```

### 3. Probar el Detector

```bash
# Probar con imagen de ejemplo
python ejemplo_uso.py
```

## 🔧 Configuración del Entorno

### Crear Entorno Virtual (Recomendado)

#### En Windows:
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

#### En macOS/Linux:
```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Desactivar Entorno Virtual

```bash
deactivate
```

## 🐛 Solución de Problemas Comunes

### Problema 1: Error al instalar MediaPipe

**Error**: `ERROR: Could not build wheels for mediapipe`

**Solución**:
```bash
# Actualizar pip
pip install --upgrade pip setuptools wheel

# Intentar nuevamente
pip install mediapipe
```

### Problema 2: Error de OpenCV

**Error**: `ImportError: libGL.so.1: cannot open shared object file`

**Solución en Linux**:
```bash
sudo apt-get update
sudo apt-get install -y libgl1-mesa-glx libglib2.0-0
```

### Problema 3: Error de permisos

**Error**: `Permission denied`

**Solución**:
```bash
# Instalar en modo usuario
pip install --user mediapipe opencv-python numpy matplotlib pillow
```

### Problema 4: Conflictos de versiones

**Solución**: Usar entorno virtual limpio
```bash
# Eliminar entorno anterior
rm -rf venv

# Crear uno nuevo
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install -r requirements.txt
```

### Problema 5: Error de memoria en video

**Error**: `MemoryError` o sistema se congela

**Solución**:
- Reducir `model_complexity` a 0
- Procesar videos de menor resolución
- Procesar en chunks más pequeños

## 📦 Instalación por Plataforma

### Ubuntu/Debian

```bash
# Actualizar sistema
sudo apt-get update
sudo apt-get upgrade

# Instalar Python y pip
sudo apt-get install python3 python3-pip python3-venv

# Instalar dependencias del sistema
sudo apt-get install -y libgl1-mesa-glx libglib2.0-0

# Crear entorno e instalar
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### macOS

```bash
# Instalar Homebrew si no lo tienes
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instalar Python
brew install python@3.11

# Crear entorno e instalar
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Windows

```powershell
# Descargar Python desde python.org si no lo tienes
# Asegurarte de marcar "Add Python to PATH" durante la instalación

# Crear entorno
python -m venv venv

# Activar entorno
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## 🎯 Primeros Pasos

Una vez instalado todo:

1. **Verificar instalación**:
   ```bash
   python test_installation.py
   ```

2. **Probar con imagen de ejemplo**:
   ```bash
   python ejemplo_uso.py
   ```

3. **Usar en tu propio código**:
   ```python
   from pose_detector import process_image
   
   landmarks, angles, pose = process_image('mi_imagen.jpg')
   print(f"Pose detectada: {pose}")
   ```

## 📊 Verificar Rendimiento

```python
from pose_detector import PoseDetector
import time

detector = PoseDetector()
start = time.time()

image, results = detector.detect_pose('persona_pose.jpg')
elapsed = time.time() - start

print(f"Tiempo de procesamiento: {elapsed:.3f} segundos")
detector.close()
```

**Tiempos esperados**:
- Imagen 1920x1080: ~0.1-0.3 segundos
- Video 1080p 30fps: ~10-30 FPS de procesamiento

## 🔄 Actualización

Para actualizar a las últimas versiones:

```bash
pip install --upgrade mediapipe opencv-python numpy matplotlib pillow
```

## 📚 Recursos Adicionales

- [Documentación de MediaPipe](https://google.github.io/mediapipe/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [NumPy Documentation](https://numpy.org/doc/)

## ✅ Checklist de Instalación

- [ ] Python 3.8+ instalado
- [ ] Entorno virtual creado y activado
- [ ] Todas las dependencias instaladas
- [ ] `test_installation.py` ejecutado exitosamente
- [ ] `ejemplo_uso.py` ejecutado exitosamente
- [ ] Imagen de prueba procesada correctamente

¡Listo para detectar poses! 🎉

---

**Última actualización**: 2025-11-18
