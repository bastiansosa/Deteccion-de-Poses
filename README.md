# 🧍 Detector de Poses con IA usando MediaPipe

Sistema completo de detección de poses humanas usando MediaPipe de Google. Detecta 33 puntos clave del cuerpo, calcula ángulos articulares y clasifica poses automáticamente.

## 🎯 Características

- ✅ **Detección de 33 puntos clave** del cuerpo humano
- ✅ **Cálculo automático de ángulos** articulares (codos, rodillas, hombros)
- ✅ **Clasificación de poses** (de pie, sentado, ejercicios)
- ✅ **Visualización avanzada** con puntos y conexiones
- ✅ **Análisis detallado** de postura y recomendaciones
- ✅ **Fácil de usar** - API simple y clara

## 📋 Requisitos

```bash
pip install mediapipe opencv-python numpy matplotlib pillow
```

## 🚀 Uso Rápido

### Ejemplo Básico

```python
from pose_detector import process_image

# Procesar una imagen - ¡Así de simple!
landmarks, angles, pose_class = process_image('mi_foto.jpg', 'resultado.jpg')
```

### Ejemplo Avanzado

```python
from pose_detector import PoseDetector

# Crear detector personalizado
detector = PoseDetector(
    model_complexity=2,  # 0, 1 o 2 (mayor = más preciso)
    min_detection_confidence=0.7
)

# Detectar pose
image, results = detector.detect_pose('mi_foto.jpg')

# Obtener landmarks
landmarks = detector.get_landmarks(results)

# Analizar ángulos
angles = detector.analyze_body_angles(landmarks)

# Clasificar pose
pose_class = detector.classify_pose(angles)

print(f"Pose detectada: {pose_class}")
print(f"Ángulos: {angles}")

detector.close()
```

## 📊 Puntos Clave Detectados (33 landmarks)

El modelo detecta los siguientes puntos:

**Cabeza y cara:**
- Nariz, ojos (izquierdo/derecho: interno, centro, externo)
- Orejas (izquierda/derecha)
- Boca (izquierda/derecha)

**Parte superior del cuerpo:**
- Hombros (izquierdo/derecho)
- Codos (izquierdo/derecho)
- Muñecas (izquierdo/derecho)
- Dedos de manos (meñique, índice, pulgar)

**Parte inferior del cuerpo:**
- Caderas (izquierda/derecha)
- Rodillas (izquierda/derecha)
- Tobillos (izquierdo/derecho)
- Talones (izquierdo/derecho)
- Dedos de pies (índice izquierdo/derecho)

## 🔧 Funcionalidades Principales

### 1. Detección de Pose

```python
detector = PoseDetector()
image, results = detector.detect_pose('imagen.jpg')
```

### 2. Visualización

```python
# Dibujar pose sobre la imagen
image_with_pose = detector.draw_pose(image, results)

# Visualización completa con análisis
landmarks, angles, pose_class = detector.visualize_results(
    image, results, 'resultado.jpg'
)
```

### 3. Análisis de Ángulos

```python
landmarks = detector.get_landmarks(results)
angles = detector.analyze_body_angles(landmarks)

print(f"Angulo codo izquierdo: {angles['left_elbow']:.1f}°")
print(f"Angulo rodilla derecha: {angles['right_knee']:.1f}°")
```

### 4. Clasificación de Poses

```python
pose_class = detector.classify_pose(angles)
# Retorna: "De pie", "Sentado", "En flexión/ejercicio", etc.
```

### 5. Cálculo de Ángulos Personalizados

```python
# Calcular ángulo entre 3 puntos cualesquiera
angle = detector.calculate_angle(point1, point2, point3)
```

## 📁 Archivos del Proyecto

```
pose_detection/
├── pose_detector.py       # Módulo principal del detector
├── ejemplo_uso.py         # Ejemplos de uso completos
├── persona_pose.jpg       # Imagen de ejemplo
├── README.md              # Esta documentación
├── resultado_pose.jpg     # Resultado generado
└── resultado_avanzado.jpg # Resultado con análisis avanzado
```

## 🎓 Ejemplos Incluidos

El archivo `ejemplo_uso.py` incluye 4 ejemplos completos:

1. **Uso Básico**: Forma más simple de usar el detector
2. **Uso Avanzado**: Control detallado y configuración personalizada
3. **Análisis Específico**: Análisis de ángulos para ejercicios
4. **Múltiples Imágenes**: Procesamiento en lote

Ejecutar todos los ejemplos:

```bash
python ejemplo_uso.py
```

## 📈 Análisis Generado

Para cada imagen, el modelo proporciona:

### Información General
- ✓ Número de landmarks detectados
- ✓ Clasificación de la pose
- ✓ Nivel de confianza

### Ángulos Articulares
- Codo izquierdo/derecho
- Rodilla izquierda/derecha
- Hombro izquierdo/derecho

### Coordenadas de Puntos Clave
- Posición X, Y, Z
- Visibilidad de cada punto
- Coordenadas normalizadas (0-1)

## 🎯 Casos de Uso

- **Análisis de ejercicios**: Verificar forma correcta en ejercicios
- **Fisioterapia**: Seguimiento de rehabilitación
- **Deportes**: Análisis de técnica deportiva
- **Fitness**: Contador de repeticiones, corrección de postura
- **Gaming**: Control de juegos por poses
- **Realidad aumentada**: Aplicaciones interactivas

## 🔬 Parámetros de Configuración

```python
PoseDetector(
    static_image_mode=True,      # True para imágenes, False para video
    model_complexity=1,           # 0, 1 o 2 (precisión vs velocidad)
    min_detection_confidence=0.5, # Confianza mínima (0.0-1.0)
    min_tracking_confidence=0.5   # Confianza seguimiento (0.0-1.0)
)
```

### Recomendaciones:
- **Imágenes estáticas**: `static_image_mode=True`, `model_complexity=2`
- **Video en tiempo real**: `static_image_mode=False`, `model_complexity=1`
- **Precisión máxima**: `model_complexity=2`, `min_detection_confidence=0.7`
- **Velocidad máxima**: `model_complexity=0`, `min_detection_confidence=0.5`

## 📊 Rendimiento

- **Velocidad**: ~30-60 FPS en video (dependiendo del hardware)
- **Precisión**: >95% en condiciones óptimas
- **Landmarks**: 33 puntos detectados
- **Memoria**: ~100-200 MB

## 🎨 Visualización

El detector genera imágenes con:
- Puntos clave marcados
- Conexiones entre puntos (esqueleto)
- Información de ángulos
- Clasificación de pose
- Estadísticas de detección

## ⚙️ API Completa

### Clase PoseDetector

**Métodos principales:**

```python
detect_pose(image_path)           # Detectar pose en imagen
get_landmarks(results)            # Obtener coordenadas de puntos
draw_pose(image, results)         # Dibujar pose sobre imagen
calculate_angle(p1, p2, p3)       # Calcular ángulo entre 3 puntos
analyze_body_angles(landmarks)    # Analizar todos los ángulos
classify_pose(angles)             # Clasificar tipo de pose
visualize_results(...)            # Visualización completa
print_analysis(...)               # Imprimir análisis detallado
close()                           # Liberar recursos
```

**Función auxiliar:**

```python
process_image(input_path, output_path)  # Procesamiento simple
```

## 🐛 Solución de Problemas

### No se detecta ninguna pose
- Asegúrate de que la persona esté completamente visible
- Verifica buena iluminación
- Reduce `min_detection_confidence`

### Detección imprecisa
- Aumenta `model_complexity` a 2
- Usa `static_image_mode=True` para imágenes
- Mejora la calidad de la imagen

### Errores de memoria
- Reduce `model_complexity`
- Procesa imágenes más pequeñas
- Cierra el detector después de usar

## 📝 Notas Técnicas

- **Tecnología**: MediaPipe Pose de Google
- **Modelo**: BlazePose GHUM 3D
- **Framework**: TensorFlow Lite
- **Coordenadas**: Normalizadas (0-1) relativos al tamaño de imagen
- **Z-coordinate**: Profundidad relativa (a menor valor, más cerca)

## 🚀 Próximas Mejoras

- [ ] Soporte para video en tiempo real
- [ ] Detección de múltiples personas
- [ ] Contador automático de repeticiones
- [ ] Base de datos de poses personalizadas
- [ ] Exportación a formatos 3D
- [ ] API REST para uso remoto

## 📄 Licencia

Este proyecto usa MediaPipe, que está bajo licencia Apache 2.0.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Puedes:
- Reportar bugs
- Sugerir nuevas características
- Mejorar la documentación
- Añadir nuevos ejemplos

## 📧 Soporte

Para preguntas o problemas, revisa la documentación de MediaPipe:
- [MediaPipe Pose](https://google.github.io/mediapipe/solutions/pose.html)
- [Documentación oficial](https://google.github.io/mediapipe/)

---

**Desarrollado MediaPipe y Python**
