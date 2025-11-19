"""
Ejemplo de uso del Detector de Poses
"""

from pose_detector import PoseDetector, process_image
import cv2


def ejemplo_basico():
    """Ejemplo básico de detección de pose"""
    print("="*70)
    print("EJEMPLO 1: USO BASICO")
    print("="*70)
    
    # Forma simple: usar la función auxiliar
    landmarks, angles, pose_class = process_image(
        'persona_pose.jpg',
        'resultado_pose.jpg'
    )


def ejemplo_avanzado():
    """Ejemplo avanzado con control detallado"""
    print("\n" + "="*70)
    print("EJEMPLO 2: USO AVANZADO")
    print("="*70)
    
    # Crear detector personalizado
    detector = PoseDetector(
        static_image_mode=True,
        model_complexity=2,  # Mayor precisión
        min_detection_confidence=0.7
    )
    
    try:
        # Detectar pose
        image, results = detector.detect_pose('persona_pose.jpg')
        
        # Obtener landmarks
        landmarks = detector.get_landmarks(results)
        
        if landmarks:
            # Analizar ángulos
            angles = detector.analyze_body_angles(landmarks)
            
            # Clasificar pose
            pose_class = detector.classify_pose(angles)
            
            print(f"\nPose detectada: {pose_class}")
            print(f"Numero de puntos detectados: {len(landmarks)}")
            print(f"Angulos calculados: {len(angles)}")
            
            # Dibujar y guardar
            image_with_pose = detector.draw_pose(image, results)
            cv2.imwrite('resultado_avanzado.jpg', image_with_pose)
            print("\nImagen guardada: resultado_avanzado.jpg")
            
        else:
            print("No se detectó ninguna pose")
            
    finally:
        detector.close()


def ejemplo_analisis_especifico():
    """Ejemplo de análisis específico de ángulos"""
    print("\n" + "="*70)
    print("EJEMPLO 3: ANALISIS ESPECIFICO DE ANGULOS")
    print("="*70)
    
    detector = PoseDetector()
    
    try:
        image, results = detector.detect_pose('persona_pose.jpg')
        landmarks = detector.get_landmarks(results)
        
        if landmarks:
            angles = detector.analyze_body_angles(landmarks)
            
            # Análisis específico para ejercicios
            print("\nANALISIS PARA EJERCICIOS:")
            
            # Verificar brazos
            if 'left_elbow' in angles:
                if angles['left_elbow'] < 90:
                    print(f"  ✓ Brazo izquierdo: FLEXIONADO ({angles['left_elbow']:.1f}°)")
                else:
                    print(f"  • Brazo izquierdo: EXTENDIDO ({angles['left_elbow']:.1f}°)")
            
            if 'right_elbow' in angles:
                if angles['right_elbow'] < 90:
                    print(f"  ✓ Brazo derecho: FLEXIONADO ({angles['right_elbow']:.1f}°)")
                else:
                    print(f"  • Brazo derecho: EXTENDIDO ({angles['right_elbow']:.1f}°)")
            
            # Verificar piernas
            if 'left_knee' in angles:
                if angles['left_knee'] < 140:
                    print(f"  ✓ Pierna izquierda: FLEXIONADA ({angles['left_knee']:.1f}°)")
                else:
                    print(f"  • Pierna izquierda: EXTENDIDA ({angles['left_knee']:.1f}°)")
            
            # Recomendaciones
            print("\nRECOMENDACIONES:")
            if 'left_knee' in angles and angles['left_knee'] < 90:
                print("  • Posible sentadilla profunda detectada")
            if 'left_elbow' in angles and 'right_elbow' in angles:
                if angles['left_elbow'] < 100 and angles['right_elbow'] < 100:
                    print("  • Posible flexión de brazos detectada")
                    
    finally:
        detector.close()


def ejemplo_multiples_imagenes():
    """Ejemplo de procesamiento de múltiples imágenes"""
    print("\n" + "="*70)
    print("EJEMPLO 4: PROCESAMIENTO DE MULTIPLES IMAGENES")
    print("="*70)
    
    imagenes = ['persona_pose.jpg']  # Añade más imágenes aquí
    
    detector = PoseDetector()
    resultados = []
    
    try:
        for i, imagen in enumerate(imagenes, 1):
            print(f"\nProcesando imagen {i}/{len(imagenes)}: {imagen}")
            
            try:
                image, results = detector.detect_pose(imagen)
                landmarks = detector.get_landmarks(results)
                
                if landmarks:
                    angles = detector.analyze_body_angles(landmarks)
                    pose_class = detector.classify_pose(angles)
                    
                    resultados.append({
                        'imagen': imagen,
                        'pose': pose_class,
                        'landmarks': len(landmarks),
                        'angles': angles
                    })
                    
                    print(f"  ✓ Pose detectada: {pose_class}")
                else:
                    print(f"  ✗ No se detectó pose")
                    
            except Exception as e:
                print(f"  ✗ Error: {e}")
        
        # Resumen
        print("\n" + "-"*70)
        print("RESUMEN DE PROCESAMIENTO:")
        print(f"Total de imágenes: {len(imagenes)}")
        print(f"Poses detectadas: {len(resultados)}")
        
        for res in resultados:
            print(f"\n  • {res['imagen']}: {res['pose']}")
            
    finally:
        detector.close()


if __name__ == "__main__":
    print("\n" + "="*70)
    print("EJEMPLOS DE USO DEL DETECTOR DE POSES")
    print("="*70)
    
    # Ejecutar ejemplos
    try:
        ejemplo_basico()
    except Exception as e:
        print(f"Error en ejemplo básico: {e}")
    
    try:
        ejemplo_avanzado()
    except Exception as e:
        print(f"Error en ejemplo avanzado: {e}")
    
    try:
        ejemplo_analisis_especifico()
    except Exception as e:
        print(f"Error en análisis específico: {e}")
    
    try:
        ejemplo_multiples_imagenes()
    except Exception as e:
        print(f"Error en múltiples imágenes: {e}")
    
    print("\n" + "="*70)
    print("EJEMPLOS COMPLETADOS")
    print("="*70)
