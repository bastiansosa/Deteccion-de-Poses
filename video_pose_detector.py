"""
Detector de Poses en Video
Extensión del detector para procesar video y webcam
"""

import cv2
import mediapipe as mp
import numpy as np
from pose_detector import PoseDetector
import time


class VideoPoseDetector:
    """
    Detector de poses para video y webcam en tiempo real
    """
    
    def __init__(self, model_complexity=1, min_detection_confidence=0.5):
        """
        Inicializa el detector de video
        
        Args:
            model_complexity: 0, 1 o 2 (mayor = más preciso pero más lento)
            min_detection_confidence: Confianza mínima (0.0-1.0)
        """
        self.detector = PoseDetector(
            static_image_mode=False,  # False para video
            model_complexity=model_complexity,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=0.5
        )
        
        self.fps_counter = []
        self.frame_count = 0
    
    def process_video_file(self, input_path: str, output_path: str = 'output_video.mp4'):
        """
        Procesa un archivo de video
        
        Args:
            input_path: Ruta al video de entrada
            output_path: Ruta para guardar el video procesado
        """
        print(f"Procesando video: {input_path}")
        
        # Abrir video
        cap = cv2.VideoCapture(input_path)
        
        if not cap.isOpened():
            raise ValueError(f"No se pudo abrir el video: {input_path}")
        
        # Propiedades del video
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"Resolución: {width}x{height}")
        print(f"FPS: {fps}")
        print(f"Total de frames: {total_frames}")
        
        # Configurar writer de video
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_num = 0
        start_time = time.time()
        
        try:
            while cap.isOpened():
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                frame_num += 1
                
                # Procesar frame
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.detector.pose.process(frame_rgb)
                
                # Dibujar pose
                if results.pose_landmarks:
                    frame = self.detector.draw_pose(frame, results)
                    
                    # Obtener y mostrar ángulos
                    landmarks = self.detector.get_landmarks(results)
                    angles = self.detector.analyze_body_angles(landmarks)
                    pose_class = self.detector.classify_pose(angles)
                    
                    # Añadir texto
                    cv2.putText(frame, f"Pose: {pose_class}", (10, 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    
                    # Mostrar ángulo de rodilla izquierda como ejemplo
                    if 'left_knee' in angles:
                        cv2.putText(frame, f"Rodilla Izq: {angles['left_knee']:.1f}°",
                                  (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                # Añadir progreso
                progress = (frame_num / total_frames) * 100
                cv2.putText(frame, f"Progreso: {progress:.1f}%", (10, height - 10),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
                # Guardar frame
                out.write(frame)
                
                # Mostrar progreso
                if frame_num % 30 == 0:
                    elapsed = time.time() - start_time
                    fps_actual = frame_num / elapsed if elapsed > 0 else 0
                    print(f"Frame {frame_num}/{total_frames} ({progress:.1f}%) - "
                          f"FPS: {fps_actual:.1f}")
        
        finally:
            cap.release()
            out.release()
            
            elapsed = time.time() - start_time
            print(f"\nVideo procesado en {elapsed:.2f} segundos")
            print(f"Video guardado en: {output_path}")
    
    def process_webcam(self, camera_index=0, show_fps=True):
        """
        Procesa video de webcam en tiempo real
        
        Args:
            camera_index: Índice de la cámara (0 por defecto)
            show_fps: Mostrar FPS en pantalla
            
        NOTA: Esta función requiere display. En entorno de servidor, 
              usa process_video_file() en su lugar.
        """
        print("Iniciando webcam...")
        print("Presiona 'q' para salir")
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            raise ValueError(f"No se pudo abrir la camara {camera_index}")
        
        # Configurar resolución
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        prev_time = time.time()
        
        try:
            while cap.isOpened():
                ret, frame = cap.read()
                
                if not ret:
                    print("No se pudo leer frame de la camara")
                    break
                
                # Calcular FPS
                current_time = time.time()
                fps = 1 / (current_time - prev_time) if (current_time - prev_time) > 0 else 0
                prev_time = current_time
                
                # Procesar frame
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.detector.pose.process(frame_rgb)
                
                # Dibujar pose
                if results.pose_landmarks:
                    frame = self.detector.draw_pose(frame, results)
                    
                    # Análisis
                    landmarks = self.detector.get_landmarks(results)
                    angles = self.detector.analyze_body_angles(landmarks)
                    pose_class = self.detector.classify_pose(angles)
                    
                    # Mostrar información
                    cv2.putText(frame, f"Pose: {pose_class}", (10, 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                    
                    y_offset = 70
                    for angle_name, angle_value in angles.items():
                        text = f"{angle_name.replace('_', ' ').title()}: {angle_value:.1f}°"
                        cv2.putText(frame, text, (10, y_offset),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                        y_offset += 25
                
                # Mostrar FPS
                if show_fps:
                    cv2.putText(frame, f"FPS: {fps:.1f}", (frame.shape[1] - 150, 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                # Mostrar frame
                cv2.imshow('Pose Detection - Presiona Q para salir', frame)
                
                # Salir con 'q'
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("Webcam cerrada")
    
    def extract_pose_data(self, video_path: str, output_csv: str = 'pose_data.csv'):
        """
        Extrae datos de pose de un video y los guarda en CSV
        
        Args:
            video_path: Ruta al video
            output_csv: Ruta del archivo CSV de salida
        """
        import csv
        
        print(f"Extrayendo datos de pose de: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError(f"No se pudo abrir el video: {video_path}")
        
        # Preparar archivo CSV
        with open(output_csv, 'w', newline='') as csvfile:
            fieldnames = ['frame', 'timestamp', 'pose_class', 
                         'left_elbow', 'right_elbow', 
                         'left_knee', 'right_knee',
                         'left_shoulder', 'right_shoulder']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            frame_num = 0
            fps = cap.get(cv2.CAP_PROP_FPS)
            
            while cap.isOpened():
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                frame_num += 1
                timestamp = frame_num / fps
                
                # Procesar frame
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.detector.pose.process(frame_rgb)
                
                # Extraer datos
                row_data = {
                    'frame': frame_num,
                    'timestamp': f'{timestamp:.2f}',
                    'pose_class': 'No detectada'
                }
                
                if results.pose_landmarks:
                    landmarks = self.detector.get_landmarks(results)
                    angles = self.detector.analyze_body_angles(landmarks)
                    pose_class = self.detector.classify_pose(angles)
                    
                    row_data['pose_class'] = pose_class
                    
                    for angle_name, angle_value in angles.items():
                        if angle_name in fieldnames:
                            row_data[angle_name] = f'{angle_value:.2f}'
                
                writer.writerow(row_data)
                
                if frame_num % 100 == 0:
                    print(f"Procesados {frame_num} frames...")
        
        cap.release()
        print(f"Datos guardados en: {output_csv}")
        print(f"Total de frames procesados: {frame_num}")
    
    def close(self):
        """Cerrar detector"""
        self.detector.close()


def ejemplo_procesar_video():
    """Ejemplo de procesamiento de video"""
    print("="*70)
    print("EJEMPLO: PROCESAMIENTO DE VIDEO")
    print("="*70)
    
    # NOTA: Necesitas un archivo de video para probar esto
    # video_detector = VideoPoseDetector(model_complexity=1)
    # video_detector.process_video_file('mi_video.mp4', 'video_procesado.mp4')
    # video_detector.close()
    
    print("\nPara procesar un video:")
    print("1. Coloca tu video en el directorio")
    print("2. Usa: video_detector.process_video_file('video.mp4')")
    print("3. El resultado se guardará con las poses detectadas")


def ejemplo_webcam():
    """Ejemplo de webcam en tiempo real"""
    print("="*70)
    print("EJEMPLO: WEBCAM EN TIEMPO REAL")
    print("="*70)
    
    # NOTA: Requiere display/monitor conectado
    # video_detector = VideoPoseDetector(model_complexity=1)
    # video_detector.process_webcam(camera_index=0)
    # video_detector.close()
    
    print("\nPara usar webcam:")
    print("1. Asegúrate de tener una cámara conectada")
    print("2. Usa: video_detector.process_webcam()")
    print("3. Presiona 'q' para salir")


def ejemplo_extraer_datos():
    """Ejemplo de extracción de datos"""
    print("="*70)
    print("EJEMPLO: EXTRACCIÓN DE DATOS A CSV")
    print("="*70)
    
    # video_detector = VideoPoseDetector()
    # video_detector.extract_pose_data('mi_video.mp4', 'datos_pose.csv')
    # video_detector.close()
    
    print("\nPara extraer datos de pose:")
    print("1. Usa: video_detector.extract_pose_data('video.mp4', 'datos.csv')")
    print("2. Obtendrás un CSV con todos los ángulos por frame")
    print("3. Útil para análisis posterior en Excel/Python")


if __name__ == "__main__":
    
    print("DETECTOR DE POSES EN VIDEO")
    
    
    ejemplo_procesar_video()
    print()
    ejemplo_webcam()
    print()
    ejemplo_extraer_datos()
    
    print("NOTA: Este módulo está diseñado para video")
    print("Para imágenes estáticas, usa pose_detector.py")
    print("="*70)
