# 📋 Índice del Proyecto - Detector de Poses con IA

## 🎯 Descripción General

Sistema completo de detección de poses humanas utilizando **MediaPipe** de Google y Python. Detecta 33 puntos clave del cuerpo, calcula ángulos articulares y clasifica poses automáticamente.

---

## 📁 Estructura del Proyecto

### 🔧 Archivos Principales

| Archivo | Descripción | Tamaño |
|---------|-------------|--------|
| **pose_detector.py** | Módulo principal del detector de poses | 14 KB |
| **ejemplo_uso.py** | Ejemplos completos de uso (4 casos) | 6.1 KB |
| **video_pose_detector.py** | Extensión para video y webcam | 13 KB |
| **test_installation.py** | Script de verificación de instalación | 4.9 KB |

### 📚 Documentación

| Archivo | Descripción | Tamaño |
|---------|-------------|--------|
| **README.md** | Documentación principal del proyecto | 7.9 KB |
| **INSTALACION.md** | Guía completa de instalación | 6.5 KB |
| **CASOS_DE_USO.md** | Ejemplos avanzados y casos de uso | 16 KB |
| **INDEX.md** | Este archivo - índice general | - |

### 📦 Configuración

| Archivo | Descripción |
|---------|-------------|
| **requirements.txt** | Lista de dependencias Python |

### 🖼️ Imágenes y Resultados

| Archivo | Descripción |
|---------|-------------|
| **persona_pose.jpg** | Imagen de ejemplo para pruebas |
| **resultado_pose.jpg** | Resultado de ejemplo básico |
| **resultado_avanzado.jpg** | Resultado con análisis avanzado |

---

## 🚀 Inicio Rápido

### 1️⃣ Instalación

```bash
# Instalar dependencias
pip install -r requirements.txt

# Verificar instalación
python test_installation.py
```

### 2️⃣ Primer Uso

```bash
# Ejecutar ejemplos
python ejemplo_uso.py
```

### 3️⃣ Uso Básico en Código

```python
from pose_detector import process_image

# Procesar una imagen
landmarks, angles, pose = process_image('mi_imagen.jpg', 'resultado.jpg')
print(f"Pose detectada: {pose}")
```

---

## 📖 Guías de Uso

### Para Principiantes
1. Lee **README.md** - Introducción y conceptos básicos
2. Ejecuta **test_installation.py** - Verifica que todo funcione
3. Ejecuta **ejemplo_uso.py** - Ve el detector en acción
4. Experimenta con tus propias imágenes

### Para Usuarios Avanzados
1. Revisa **CASOS_DE_USO.md** - Ejemplos avanzados
2. Explora **video_pose_detector.py** - Procesamiento de video
3. Personaliza los parámetros del detector
4. Desarrolla tus propias aplicaciones

### Para Desarrolladores
1. Estudia **pose_detector.py** - API completa
2. Lee **CASOS_DE_USO.md** - Integración con aplicaciones
3. Modifica y extiende las funcionalidades
4. Contribuye al proyecto

---

## 🎓 Contenido por Documento

### 📄 README.md
- ✓ Características del sistema
- ✓ Instalación rápida
- ✓ Ejemplos de uso básico
- ✓ API completa
- ✓ Solución de problemas
- ✓ Configuración de parámetros

### 📄 INSTALACION.md
- ✓ Requisitos del sistema
- ✓ Instalación paso a paso
- ✓ Configuración de entorno virtual
- ✓ Verificación de instalación
- ✓ Solución de problemas comunes
- ✓ Guías por plataforma (Windows/Mac/Linux)

### 📄 CASOS_DE_USO.md
- ✓ Análisis de ejercicios (sentadillas, flexiones)
- ✓ Contador de repeticiones
- ✓ Corrección de postura
- ✓ Análisis de técnica deportiva
- ✓ Integración con aplicaciones (API REST)
- ✓ Procesamiento en lote

---

## 🔍 Funcionalidades Principales

### Detección de Poses
```python
detector = PoseDetector()
image, results = detector.detect_pose('imagen.jpg')
```

### Análisis de Ángulos
```python
landmarks = detector.get_landmarks(results)
angles = detector.analyze_body_angles(landmarks)
print(f"Codo izquierdo: {angles['left_elbow']:.1f}°")
```

### Clasificación de Poses
```python
pose_class = detector.classify_pose(angles)
# Retorna: "De pie", "Sentado", "En flexión/ejercicio", etc.
```

### Visualización
```python
landmarks, angles, pose = detector.visualize_results(
    image, results, 'resultado.jpg'
)
```

---

## 📊 Capacidades del Sistema

- **Puntos Detectados**: 33 landmarks del cuerpo
- **Ángulos Calculados**: 6 ángulos principales (codos, rodillas, hombros)
- **Clasificación**: Automática de poses comunes
- **Velocidad**: ~30-60 FPS en video
- **Precisión**: >95% en condiciones óptimas
- **Formatos**: Imágenes (JPG, PNG) y Video (MP4, AVI, etc.)

---

## 🎯 Casos de Uso Incluidos

### 1. Análisis de Ejercicios
- Detector de sentadillas con feedback
- Analizador de flexiones
- Verificador de técnica

### 2. Contador de Repeticiones
- Contador universal configurable
- Detección automática de estados
- Visualización en tiempo real

### 3. Corrección de Postura
- Análisis de postura al sentarse
- Sistema de puntuación
- Feedback detallado

### 4. Procesamiento en Lote
- Análisis de directorios completos
- Exportación a CSV
- Estadísticas agregadas

### 5. Integración con APIs
- Ejemplo de API REST con Flask
- Cliente Python para consumir API
- Formato JSON de entrada/salida

---

## 🛠️ Ejemplos de Código

### Ejemplo 1: Uso Básico
```python
from pose_detector import process_image
landmarks, angles, pose = process_image('foto.jpg')
```

### Ejemplo 2: Configuración Personalizada
```python
detector = PoseDetector(
    model_complexity=2,  # Máxima precisión
    min_detection_confidence=0.7
)
```

### Ejemplo 3: Análisis de Video
```python
from video_pose_detector import VideoPoseDetector
video_detector = VideoPoseDetector()
video_detector.process_video_file('video.mp4', 'output.mp4')
```

### Ejemplo 4: Extracción de Datos
```python
video_detector.extract_pose_data('video.mp4', 'datos.csv')
```

---

## 📈 Roadmap y Mejoras Futuras

- [ ] Detección de múltiples personas simultáneas
- [ ] Contador automático de repeticiones mejorado
- [ ] Base de datos de poses personalizadas
- [ ] Exportación a formatos 3D
- [ ] API REST con autenticación
- [ ] Interfaz gráfica de usuario (GUI)
- [ ] Soporte para más tipos de ejercicios
- [ ] Análisis de simetría corporal

---

## 🤝 Contribuciones

Este proyecto está abierto a contribuciones. Puedes:
- Reportar bugs o problemas
- Sugerir nuevas características
- Mejorar la documentación
- Añadir nuevos ejemplos de uso
- Optimizar el código existente

---

## 📚 Recursos y Referencias

### Tecnologías Utilizadas
- **MediaPipe**: Framework de Google para ML aplicado
- **OpenCV**: Procesamiento de imágenes y video
- **NumPy**: Computación numérica
- **Matplotlib**: Visualización de datos

### Enlaces Útiles
- [MediaPipe Pose Documentation](https://google.github.io/mediapipe/solutions/pose.html)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Pose Landmark Model](https://google.github.io/mediapipe/solutions/pose.html#pose-landmark-model)

---

## 📝 Notas de Versión

### Versión 1.0 (Actual)
- ✓ Detección de 33 puntos clave
- ✓ Cálculo de 6 ángulos principales
- ✓ Clasificación básica de poses
- ✓ Visualización avanzada
- ✓ Soporte para imágenes y video
- ✓ Ejemplos completos
- ✓ Documentación exhaustiva

---

## 🎯 Próximos Pasos Recomendados

1. **Principiante**: 
   - Instala las dependencias
   - Ejecuta `ejemplo_uso.py`
   - Prueba con tus propias imágenes

2. **Intermedio**:
   - Lee `CASOS_DE_USO.md`
   - Implementa un contador de repeticiones
   - Prueba con video

3. **Avanzado**:
   - Desarrolla una aplicación personalizada
   - Integra con API REST
   - Contribuye al proyecto

---

## 📧 Soporte y Ayuda

- **Problemas de instalación**: Ver `INSTALACION.md`
- **Errores en ejecución**: Ejecutar `test_installation.py`
- **Dudas de uso**: Revisar `CASOS_DE_USO.md`
- **Documentación API**: Ver `README.md`

---

## ✅ Checklist de Inicio

- [ ] Python 3.8+ instalado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Verificación exitosa (`python test_installation.py`)
- [ ] Ejemplos ejecutados (`python ejemplo_uso.py`)
- [ ] README leído
- [ ] Primera imagen procesada correctamente

---

## 🎉 ¡Listo para Comenzar!

Tienes todo lo necesario para:
- ✓ Detectar poses en imágenes
- ✓ Procesar video en tiempo real
- ✓ Analizar ejercicios
- ✓ Contar repeticiones
- ✓ Verificar postura
- ✓ Desarrollar aplicaciones personalizadas

**¡Comienza ahora con `python ejemplo_uso.py`!** 🚀

---

**Desarrollado con MediaPipe y Python** | **Última actualización: 2025-11-18**
