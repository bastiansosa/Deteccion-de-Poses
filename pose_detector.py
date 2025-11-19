"""
Detector de Poses con MediaPipe
Modelo de IA para detectar poses humanas en imagenes
"""

import cv2
import mediapipe as mp
import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Optional, Dict
import math


def setup_matplotlib_for_plotting():
    """
    Configuración de matplotlib para visualización
    """
    import warnings
    import matplotlib.pyplot as plt
    
    warnings.filterwarnings('default')
    plt.switch_backend("Agg")
    plt.style.use("seaborn-v0_8")
    plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "WenQuanYi Zen Hei", 
                                        "PingFang SC", "Arial Unicode MS", "Hiragino Sans GB"]
    plt.rcParams["axes.unicode_minus"] = False


class PoseDetector:
    """
    Clase principal para detectar poses humanas usando MediaPipe
    """
    
    def __init__(self, 
                 static_image_mode=True,
                 model_complexity=1,
                 min_detection_confidence=0.5,
                 min_tracking_confidence=0.5):
        """
        Inicializa el detector de poses
        
        Args:
            static_image_mode: True para imágenes estáticas, False para video
            model_complexity: 0, 1 o 2. Mayor número = más precisión pero más lento
            min_detection_confidence: Confianza mínima para detección (0.0 a 1.0)
            min_tracking_confidence: Confianza mínima para seguimiento (0.0 a 1.0)
        """
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        self.pose = self.mp_pose.Pose(
            static_image_mode=static_image_mode,
            model_complexity=model_complexity,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        
        # Nombres de los puntos clave (33 puntos en total)
        self.landmark_names = [
            "NOSE", "LEFT_EYE_INNER", "LEFT_EYE", "LEFT_EYE_OUTER",
            "RIGHT_EYE_INNER", "RIGHT_EYE", "RIGHT_EYE_OUTER",
            "LEFT_EAR", "RIGHT_EAR", "MOUTH_LEFT", "MOUTH_RIGHT",
            "LEFT_SHOULDER", "RIGHT_SHOULDER", "LEFT_ELBOW", "RIGHT_ELBOW",
            "LEFT_WRIST", "RIGHT_WRIST", "LEFT_PINKY", "RIGHT_PINKY",
            "LEFT_INDEX", "RIGHT_INDEX", "LEFT_THUMB", "RIGHT_THUMB",
            "LEFT_HIP", "RIGHT_HIP", "LEFT_KNEE", "RIGHT_KNEE",
            "LEFT_ANKLE", "RIGHT_ANKLE", "LEFT_HEEL", "RIGHT_HEEL",
            "LEFT_FOOT_INDEX", "RIGHT_FOOT_INDEX"
        ]
    
    def detect_pose(self, image_path: str) -> Tuple[np.ndarray, Optional[object]]:
        """
        Detecta la pose en una imagen
        
        Args:
            image_path: Ruta a la imagen
            
        Returns:
            Tupla con la imagen y los resultados de la detección
        """
        # Leer la imagen
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"No se pudo leer la imagen: {image_path}")
        
        # Convertir de BGR a RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Procesar la imagen
        results = self.pose.process(image_rgb)
        
        return image, results
    
    def draw_pose(self, image: np.ndarray, results: object) -> np.ndarray:
        """
        Dibuja la pose detectada sobre la imagen
        
        Args:
            image: Imagen original
            results: Resultados de la detección
            
        Returns:
            Imagen con la pose dibujada
        """
        image_copy = image.copy()
        
        if results.pose_landmarks:
            # Dibujar landmarks y conexiones
            self.mp_drawing.draw_landmarks(
                image_copy,
                results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=self.mp_drawing_styles.get_default_pose_landmarks_style()
            )
        
        return image_copy
    
    def get_landmarks(self, results: object) -> Optional[List[Dict]]:
        """
        Extrae las coordenadas de los landmarks
        
        Args:
            results: Resultados de la detección
            
        Returns:
            Lista de diccionarios con información de cada landmark
        """
        if not results.pose_landmarks:
            return None
        
        landmarks = []
        h, w = 480, 640  # Dimensiones de referencia
        
        for idx, landmark in enumerate(results.pose_landmarks.landmark):
            landmarks.append({
                'name': self.landmark_names[idx],
                'x': landmark.x,
                'y': landmark.y,
                'z': landmark.z,
                'visibility': landmark.visibility
            })
        
        return landmarks
    
    def calculate_angle(self, point1: Tuple, point2: Tuple, point3: Tuple) -> float:
        """
        Calcula el angulo entre tres puntos
        
        Args:
            point1: Primer punto (x, y)
            point2: Punto medio (vértice del ángulo)
            point3: Tercer punto (x, y)
            
        Returns:
            Angulo en grados
        """
        # Vectores
        vector1 = np.array([point1[0] - point2[0], point1[1] - point2[1]])
        vector2 = np.array([point3[0] - point2[0], point3[1] - point2[1]])
        
        # Calcular angulo
        cosine_angle = np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2))
        angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0))
        
        return np.degrees(angle)
    
    def analyze_body_angles(self, landmarks: List[Dict]) -> Dict[str, float]:
        """
        Analiza ángulos importantes del cuerpo
        
        Args:
            landmarks: Lista de landmarks
            
        Returns:
            Diccionario con los ángulos calculados
        """
        if not landmarks:
            return {}
        
        # Crear diccionario para acceso rápido
        lm_dict = {lm['name']: (lm['x'], lm['y']) for lm in landmarks}
        
        angles = {}
        
        # Ángulo del codo izquierdo
        if all(k in lm_dict for k in ['LEFT_SHOULDER', 'LEFT_ELBOW', 'LEFT_WRIST']):
            angles['left_elbow'] = self.calculate_angle(
                lm_dict['LEFT_SHOULDER'],
                lm_dict['LEFT_ELBOW'],
                lm_dict['LEFT_WRIST']
            )
        
        # Ángulo del codo derecho
        if all(k in lm_dict for k in ['RIGHT_SHOULDER', 'RIGHT_ELBOW', 'RIGHT_WRIST']):
            angles['right_elbow'] = self.calculate_angle(
                lm_dict['RIGHT_SHOULDER'],
                lm_dict['RIGHT_ELBOW'],
                lm_dict['RIGHT_WRIST']
            )
        
        # Ángulo de la rodilla izquierda
        if all(k in lm_dict for k in ['LEFT_HIP', 'LEFT_KNEE', 'LEFT_ANKLE']):
            angles['left_knee'] = self.calculate_angle(
                lm_dict['LEFT_HIP'],
                lm_dict['LEFT_KNEE'],
                lm_dict['LEFT_ANKLE']
            )
        
        # Ángulo de la rodilla derecha
        if all(k in lm_dict for k in ['RIGHT_HIP', 'RIGHT_KNEE', 'RIGHT_ANKLE']):
            angles['right_knee'] = self.calculate_angle(
                lm_dict['RIGHT_HIP'],
                lm_dict['RIGHT_KNEE'],
                lm_dict['RIGHT_ANKLE']
            )
        
        # Ángulo del hombro izquierdo
        if all(k in lm_dict for k in ['LEFT_ELBOW', 'LEFT_SHOULDER', 'LEFT_HIP']):
            angles['left_shoulder'] = self.calculate_angle(
                lm_dict['LEFT_ELBOW'],
                lm_dict['LEFT_SHOULDER'],
                lm_dict['LEFT_HIP']
            )
        
        # Ángulo del hombro derecho
        if all(k in lm_dict for k in ['RIGHT_ELBOW', 'RIGHT_SHOULDER', 'RIGHT_HIP']):
            angles['right_shoulder'] = self.calculate_angle(
                lm_dict['RIGHT_ELBOW'],
                lm_dict['RIGHT_SHOULDER'],
                lm_dict['RIGHT_HIP']
            )
        
        return angles
    
    def classify_pose(self, angles: Dict[str, float]) -> str:
        """
        Clasifica la pose básica basada en los ángulos
        
        Args:
            angles: Diccionario con los ángulos del cuerpo
            
        Returns:
            Nombre de la pose detectada
        """
        if not angles:
            return "Pose no detectada"
        
        # Clasificación simple de poses
        left_knee = angles.get('left_knee', 180)
        right_knee = angles.get('right_knee', 180)
        left_elbow = angles.get('left_elbow', 180)
        right_elbow = angles.get('right_elbow', 180)
        
        # De pie (rodillas casi extendidas)
        if left_knee > 160 and right_knee > 160:
            if left_elbow < 100 or right_elbow < 100:
                return "De pie con brazos flexionados"
            return "De pie"
        
        # Sentado (rodillas flexionadas)
        elif left_knee < 120 and right_knee < 120:
            return "Sentado"
        
        # Posible flexión/ejercicio
        elif left_knee < 140 or right_knee < 140:
            return "En flexión/ejercicio"
        
        return "Pose personalizada"
    
    def visualize_results(self, image: np.ndarray, results: object, 
                         output_path: str = 'pose_detection_result.jpg'):
        """
        Visualiza y guarda los resultados completos
        
        Args:
            image: Imagen original
            results: Resultados de la detección
            output_path: Ruta donde guardar la imagen
        """
        setup_matplotlib_for_plotting()
        
        # Obtener landmarks y análisis
        landmarks = self.get_landmarks(results)
        angles = self.analyze_body_angles(landmarks) if landmarks else {}
        pose_class = self.classify_pose(angles)
        
        # Dibujar pose
        image_with_pose = self.draw_pose(image, results)
        image_rgb = cv2.cvtColor(image_with_pose, cv2.COLOR_BGR2RGB)
        
        # Crear figura
        fig, axes = plt.subplots(1, 2, figsize=(16, 8))
        
        # Imagen original
        axes[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        axes[0].set_title('Imagen Original', fontsize=14, fontweight='bold')
        axes[0].axis('off')
        
        # Imagen con pose
        axes[1].imshow(image_rgb)
        axes[1].set_title('Pose Detectada', fontsize=14, fontweight='bold')
        axes[1].axis('off')
        
        # Añadir información de ángulos
        info_text = f"Clasificacion: {pose_class}\n\nAngulos detectados:\n"
        for angle_name, angle_value in angles.items():
            info_text += f"{angle_name}: {angle_value:.1f}°\n"
        
        plt.figtext(0.5, 0.02, info_text, ha='center', fontsize=10, 
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout(rect=[0, 0.1, 1, 1])
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"\nResultado guardado en: {output_path}")
        plt.close()
        
        return landmarks, angles, pose_class
    
    def print_analysis(self, landmarks: List[Dict], angles: Dict[str, float], pose_class: str):
        """
        Imprime el análisis detallado de la pose
        
        Args:
            landmarks: Lista de landmarks detectados
            angles: Diccionario de ángulos
            pose_class: Clasificación de la pose
        """
        print("\n" + "="*60)
        print("ANALISIS DE POSE DETECTADA")
        print("="*60)
        
        if landmarks:
            print(f"\n✓ Landmarks detectados: {len(landmarks)}/33")
            print(f"✓ Clasificacion de pose: {pose_class}")
            
            print("\n--- ANGULOS ARTICULARES ---")
            for angle_name, angle_value in angles.items():
                print(f"  • {angle_name.replace('_', ' ').title()}: {angle_value:.1f}°")
            
            print("\n--- PUNTOS CLAVE PRINCIPALES ---")
            important_points = ['NOSE', 'LEFT_SHOULDER', 'RIGHT_SHOULDER', 
                              'LEFT_ELBOW', 'RIGHT_ELBOW', 'LEFT_WRIST', 
                              'RIGHT_WRIST', 'LEFT_HIP', 'RIGHT_HIP',
                              'LEFT_KNEE', 'RIGHT_KNEE', 'LEFT_ANKLE', 'RIGHT_ANKLE']
            
            for lm in landmarks:
                if lm['name'] in important_points:
                    print(f"  • {lm['name']}: (x={lm['x']:.3f}, y={lm['y']:.3f}, "
                          f"visibilidad={lm['visibility']:.3f})")
        else:
            print("\n✗ No se detectó ninguna pose en la imagen")
        
        print("\n" + "="*60)
    
    def close(self):
        """Cierra el detector y libera recursos"""
        self.pose.close()


# Función auxiliar para procesar una imagen
def process_image(image_path: str, output_path: str = 'pose_result.jpg'):
    """
    Función auxiliar para procesar una imagen de manera simple
    
    Args:
        image_path: Ruta a la imagen de entrada
        output_path: Ruta para guardar el resultado
    """
    detector = PoseDetector()
    
    try:
        # Detectar pose
        image, results = detector.detect_pose(image_path)
        
        # Visualizar y analizar
        landmarks, angles, pose_class = detector.visualize_results(
            image, results, output_path
        )
        
        # Imprimir análisis
        detector.print_analysis(landmarks, angles, pose_class)
        
        return landmarks, angles, pose_class
        
    finally:
        detector.close()


if __name__ == "__main__":
    # Ejemplo de uso
    print("Detector de Poses con MediaPipe - Modelo de IA")
    print("Para usar este modelo, llama a process_image('ruta/imagen.jpg')")
