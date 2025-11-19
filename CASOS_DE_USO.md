# 🎯 Casos de Uso y Ejemplos Avanzados

## 📚 Índice

1. [Análisis de Ejercicios]
2. [Contador de Repeticiones]
3. [Corrección de Postura]
4. [Análisis de Técnica Deportiva]
5. [Integración con Aplicaciones]
6. [Procesamiento en Lote]

---

## 1. Análisis de Ejercicios

### Detector de Sentadillas

```python
from pose_detector import PoseDetector

class SquatAnalyzer:
    """Analiza la técnica de sentadillas"""
    
    def __init__(self):
        self.detector = PoseDetector(model_complexity=2)
    
    def analyze_squat(self, image_path):
        """Analiza una sentadilla"""
        image, results = self.detector.detect_pose(image_path)
        
        if not results.pose_landmarks:
            return "No se detectó persona"
        
        landmarks = self.detector.get_landmarks(results)
        angles = self.detector.analyze_body_angles(landmarks)
        
        # Verificar ángulo de rodillas
        left_knee = angles.get('left_knee', 180)
        right_knee = angles.get('right_knee', 180)
        
        # Clasificar profundidad
        avg_knee = (left_knee + right_knee) / 2
        
        if avg_knee < 90:
            depth = "Sentadilla profunda"
            feedback = " Excelente profundidad"
        elif avg_knee < 110:
            depth = "Sentadilla paralela"
            feedback = " Buena profundidad"
        elif avg_knee < 140:
            depth = "Sentadilla parcial"
            feedback = " Intenta bajar más"
        else:
            depth = "No es sentadilla"
            feedback = " Necesitas flexionar más las rodillas"
        
        return {
            'depth': depth,
            'left_knee': left_knee,
            'right_knee': right_knee,
            'average_knee': avg_knee,
            'feedback': feedback
        }

# Uso
analyzer = SquatAnalyzer()
result = analyzer.analyze_squat('sentadilla.jpg')
print(f"Tipo: {result['depth']}")
print(f"Ángulo promedio: {result['average_knee']:.1f}°")
print(f"Feedback: {result['feedback']}")
```

### Detector de Flexiones

```python
class PushUpAnalyzer:
    """Analiza la técnica de flexiones"""
    
    def __init__(self):
        self.detector = PoseDetector(model_complexity=2)
    
    def analyze_pushup(self, image_path):
        """Analiza una flexión"""
        image, results = self.detector.detect_pose(image_path)
        
        if not results.pose_landmarks:
            return None
        
        landmarks = self.detector.get_landmarks(results)
        angles = self.detector.analyze_body_angles(landmarks)
        
        # Verificar ángulos
        left_elbow = angles.get('left_elbow', 180)
        right_elbow = angles.get('right_elbow', 180)
        left_shoulder = angles.get('left_shoulder', 0)
        
        avg_elbow = (left_elbow + right_elbow) / 2
        
        # Clasificar posición
        if avg_elbow < 90:
            position = "Posición baja (abajo)"
            feedback = " Buen rango de movimiento"
        elif avg_elbow < 140:
            position = "Posición media"
            feedback = " Puedes bajar un poco más"
        else:
            position = "Posición alta (arriba)"
            feedback = " Brazos extendidos"
        
        # Verificar alineación
        if 150 < left_shoulder < 200:
            alignment = " Cuerpo alineado"
        else:
            alignment = " Verifica alineación de cuerpo"
        
        return {
            'position': position,
            'elbow_angle': avg_elbow,
            'feedback': feedback,
            'alignment': alignment
        }
```

---

## 2. Contador de Repeticiones

### Contador Universal de Ejercicios

```python
class RepetitionCounter:
    """Cuenta repeticiones de ejercicios automáticamente"""
    
    def __init__(self, exercise_type='squat'):
        self.detector = PoseDetector(static_image_mode=False)
        self.exercise_type = exercise_type
        self.rep_count = 0
        self.state = 'up'  # 'up' o 'down'
        
        # Umbrales por tipo de ejercicio
        self.thresholds = {
            'squat': {'down': 110, 'up': 160},
            'pushup': {'down': 90, 'up': 160},
            'curl': {'down': 45, 'up': 160}
        }
    
    def process_frame(self, frame):
        """Procesa un frame y cuenta repeticiones"""
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.pose.process(frame_rgb)
        
        if not results.pose_landmarks:
            return frame, self.rep_count
        
        landmarks = self.detector.get_landmarks(results)
        angles = self.detector.analyze_body_angles(landmarks)
        
        # Seleccionar ángulo según ejercicio
        if self.exercise_type == 'squat':
            angle = (angles.get('left_knee', 180) + 
                    angles.get('right_knee', 180)) / 2
        elif self.exercise_type == 'pushup':
            angle = (angles.get('left_elbow', 180) + 
                    angles.get('right_elbow', 180)) / 2
        elif self.exercise_type == 'curl':
            angle = angles.get('left_elbow', 180)
        
        # Detectar cambio de estado
        threshold_down = self.thresholds[self.exercise_type]['down']
        threshold_up = self.thresholds[self.exercise_type]['up']
        
        if self.state == 'up' and angle < threshold_down:
            self.state = 'down'
        elif self.state == 'down' and angle > threshold_up:
            self.state = 'up'
            self.rep_count += 1
        
        # Dibujar en frame
        frame = self.detector.draw_pose(frame, results)
        
        # Añadir información
        cv2.putText(frame, f"Repeticiones: {self.rep_count}", 
                   (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
        cv2.putText(frame, f"Estado: {self.state.upper()}", 
                   (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        cv2.putText(frame, f"Angulo: {angle:.1f}°", 
                   (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 2)
        
        return frame, self.rep_count

# Uso con video
import cv2

counter = RepetitionCounter(exercise_type='squat')
cap = cv2.VideoCapture('sentadillas.mp4')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    frame, reps = counter.process_frame(frame)
    cv2.imshow('Contador de Repeticiones', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"Total de repeticiones: {counter.rep_count}")
```

---

## 3. Corrección de Postura

### Detector de Postura al Sentarse

```python
class PostureChecker:
    """Verifica y corrige postura al sentarse"""
    
    def __init__(self):
        self.detector = PoseDetector()
    
    def check_sitting_posture(self, image_path):
        """Analiza postura al sentarse"""
        image, results = self.detector.detect_pose(image_path)
        
        if not results.pose_landmarks:
            return None
        
        landmarks = self.detector.get_landmarks(results)
        
        # Obtener puntos clave
        nose = landmarks[0]
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]
        left_hip = landmarks[23]
        right_hip = landmarks[24]
        
        # Calcular alineación vertical
        avg_shoulder_y = (left_shoulder['y'] + right_shoulder['y']) / 2
        avg_hip_y = (left_hip['y'] + right_hip['y']) / 2
        nose_y = nose['y']
        
        # Verificar inclinación
        shoulder_hip_diff = abs(avg_shoulder_y - avg_hip_y)
        
        feedback = []
        score = 100
        
        # Verificar cabeza adelantada
        if nose['x'] < left_shoulder['x'] - 0.1:
            feedback.append(" Cabeza muy adelante - corrige posición")
            score -= 20
        else:
            feedback.append(" Posición de cabeza correcta")
        
        # Verificar hombros caídos
        shoulder_tilt = abs(left_shoulder['y'] - right_shoulder['y'])
        if shoulder_tilt > 0.05:
            feedback.append(" Hombros desnivelados - equilibra postura")
            score -= 15
        else:
            feedback.append(" Hombros nivelados")
        
        # Verificar espalda encorvada
        if shoulder_hip_diff < 0.3:
            feedback.append(" Espalda encorvada - siéntate derecho")
            score -= 25
        else:
            feedback.append(" Espalda recta")
        
        return {
            'score': max(0, score),
            'feedback': feedback,
            'classification': self._classify_posture(score)
        }
    
    def _classify_posture(self, score):
        """Clasifica la calidad de la postura"""
        if score >= 90:
            return "Excelente postura"
        elif score >= 75:
            return "Buena postura"
        elif score >= 60:
            return "Postura aceptable"
        else:
            return "Postura necesita corrección"

# Uso
checker = PostureChecker()
result = checker.check_sitting_posture('sentado.jpg')
print(f"Puntuación: {result['score']}/100")
print(f"Clasificación: {result['classification']}")
for feedback in result['feedback']:
    print(f"  {feedback}")
```

---

## 4. Análisis de Técnica Deportiva

### Análisis de Lanzamiento

```python
class ThrowingAnalyzer:
    """Analiza técnica de lanzamiento"""
    
    def __init__(self):
        self.detector = PoseDetector()
    
    def analyze_throw(self, image_path):
        """Analiza fase de lanzamiento"""
        image, results = self.detector.detect_pose(image_path)
        
        if not results.pose_landmarks:
            return None
        
        landmarks = self.detector.get_landmarks(results)
        angles = self.detector.analyze_body_angles(landmarks)
        
        # Analizar brazo de lanzamiento (asumimos derecho)
        shoulder_angle = angles.get('right_shoulder', 0)
        elbow_angle = angles.get('right_elbow', 0)
        
        # Determinar fase
        if elbow_angle < 90 and shoulder_angle > 100:
            phase = "Fase de carga"
            advice = "Mantén el codo alto"
        elif elbow_angle > 120 and shoulder_angle > 120:
            phase = "Fase de aceleración"
            advice = "Extiende completamente el brazo"
        else:
            phase = "Fase de seguimiento"
            advice = "Controla el movimiento"
        
        return {
            'phase': phase,
            'shoulder_angle': shoulder_angle,
            'elbow_angle': elbow_angle,
            'advice': advice
        }
```

---

## 5. Integración con Aplicaciones

### API REST con Flask

```python
from flask import Flask, request, jsonify
from pose_detector import PoseDetector
import cv2
import numpy as np
import base64

app = Flask(__name__)
detector = PoseDetector()

@app.route('/detect_pose', methods=['POST'])
def detect_pose_api():
    """API endpoint para detección de poses"""
    
    # Recibir imagen en base64
    data = request.json
    image_b64 = data.get('image')
    
    # Decodificar imagen
    image_bytes = base64.b64decode(image_b64)
    nparr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Procesar
    results = detector.pose.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    
    if not results.pose_landmarks:
        return jsonify({'error': 'No pose detected'}), 400
    
    # Extraer información
    landmarks = detector.get_landmarks(results)
    angles = detector.analyze_body_angles(landmarks)
    pose_class = detector.classify_pose(angles)
    
    return jsonify({
        'pose_class': pose_class,
        'angles': angles,
        'landmark_count': len(landmarks)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

### Cliente Python para API

```python
import requests
import base64

def send_image_to_api(image_path):
    """Envía imagen a la API"""
    
    # Leer y codificar imagen
    with open(image_path, 'rb') as f:
        image_b64 = base64.b64encode(f.read()).decode()
    
    # Enviar request
    response = requests.post('http://localhost:5000/detect_pose',
                           json={'image': image_b64})
    
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Uso
result = send_image_to_api('mi_pose.jpg')
print(f"Pose detectada: {result['pose_class']}")
```

---

## 6. Procesamiento en Lote

### Análisis de Dataset Completo

```python
import os
from pathlib import Path
import pandas as pd

class BatchPoseAnalyzer:
    """Procesa múltiples imágenes en lote"""
    
    def __init__(self):
        self.detector = PoseDetector()
    
    def analyze_directory(self, directory_path, output_csv='results.csv'):
        """Analiza todas las imágenes en un directorio"""
        
        results = []
        image_files = list(Path(directory_path).glob('*.jpg')) + \
                     list(Path(directory_path).glob('*.png'))
        
        print(f"Procesando {len(image_files)} imágenes...")
        
        for i, image_path in enumerate(image_files, 1):
            print(f"[{i}/{len(image_files)}] {image_path.name}")
            
            try:
                image, pose_results = self.detector.detect_pose(str(image_path))
                
                if pose_results.pose_landmarks:
                    landmarks = self.detector.get_landmarks(pose_results)
                    angles = self.detector.analyze_body_angles(landmarks)
                    pose_class = self.detector.classify_pose(angles)
                    
                    results.append({
                        'filename': image_path.name,
                        'pose_class': pose_class,
                        'landmark_count': len(landmarks),
                        **{f'angle_{k}': v for k, v in angles.items()}
                    })
                else:
                    results.append({
                        'filename': image_path.name,
                        'pose_class': 'No detectada',
                        'landmark_count': 0
                    })
                    
            except Exception as e:
                print(f"  Error: {e}")
                results.append({
                    'filename': image_path.name,
                    'pose_class': 'Error',
                    'error': str(e)
                })
        
        # Guardar a CSV
        df = pd.DataFrame(results)
        df.to_csv(output_csv, index=False)
        print(f"\nResultados guardados en: {output_csv}")
        
        return df

# Uso
analyzer = BatchPoseAnalyzer()
df = analyzer.analyze_directory('mis_imagenes/', 'analisis_completo.csv')

# Estadísticas
print(f"\nEstadísticas:")
print(df['pose_class'].value_counts())
```
---

## 📚 Recursos Adicionales

- [Documentación completa de MediaPipe Pose](https://google.github.io/mediapipe/solutions/pose.html)
- [Lista completa de landmarks](https://google.github.io/mediapipe/solutions/pose.html#pose-landmark-model)
- [Ejemplos oficiales](https://github.com/google/mediapipe/tree/master/mediapipe/examples)

