"""
Script de verificación de instalación
Verifica que todas las dependencias estén correctamente instaladas
"""

import sys

def verificar_instalacion():
    """Verifica que todas las dependencias estén instaladas"""
    
    print("="*70)
    print("VERIFICACIÓN DE INSTALACIÓN - DETECTOR DE POSES")
    print("="*70)
    
    # Verificar Python
    print(f"\n✓ Python: {sys.version}")
    
    if sys.version_info < (3, 8):
        print(" ADVERTENCIA: Se recomienda Python 3.8 o superior")
    
    # Verificar dependencias
    dependencias = {
        'mediapipe': 'MediaPipe',
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'matplotlib': 'Matplotlib',
        'PIL': 'Pillow'
    }
    
    print("\n--- Verificando dependencias ---\n")
    
    todas_instaladas = True
    versiones = {}
    
    for modulo, nombre in dependencias.items():
        try:
            if modulo == 'PIL':
                import PIL
                version = PIL.__version__
            else:
                mod = __import__(modulo)
                version = mod.__version__
            
            print(f" {nombre:15} : v{version}")
            versiones[nombre] = version
            
        except ImportError as e:
            print(f" {nombre:15} : NO INSTALADO")
            print(f"  Error: {e}")
            todas_instaladas = False
        except AttributeError:
            print(f" {nombre:15} : Instalado (versión no disponible)")
            versiones[nombre] = "desconocida"
    
    # Verificar funcionalidad de MediaPipe
    print("\n--- Verificando funcionalidad de MediaPipe ---\n")
    
    try:
        import mediapipe as mp
        mp_pose = mp.solutions.pose
        pose = mp_pose.Pose(
            static_image_mode=True,
            min_detection_confidence=0.5
        )
        pose.close()
        print(" MediaPipe Pose: Funcional")
    except Exception as e:
        print(f" MediaPipe Pose: Error - {e}")
        todas_instaladas = False
    
    # Verificar OpenCV
    print("\n--- Verificando funcionalidad de OpenCV ---\n")
    
    try:
        import cv2
        import numpy as np
        
        # Crear imagen de prueba
        test_image = np.zeros((100, 100, 3), dtype=np.uint8)
        
        # Verificar lectura/escritura
        cv2.imwrite('/tmp/test_opencv.jpg', test_image)
        loaded = cv2.imread('/tmp/test_opencv.jpg')
        
        if loaded is not None:
            print(" OpenCV: Funcional (lectura/escritura OK)")
        else:
            print("  OpenCV: Advertencia en lectura de imágenes")
            
    except Exception as e:
        print(f" OpenCV: Error - {e}")
        todas_instaladas = False
    
    # Verificar Matplotlib
    print("\n--- Verificando funcionalidad de Matplotlib ---\n")
    
    try:
        import matplotlib
        matplotlib.use('Agg')  # Backend sin GUI
        import matplotlib.pyplot as plt
        
        # Crear gráfico de prueba
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3], [1, 2, 3])
        plt.savefig('/tmp/test_matplotlib.png')
        plt.close()
        
        print(" Matplotlib: Funcional")
    except Exception as e:
        print(f" Matplotlib: Error - {e}")
        todas_instaladas = False
    
    # Prueba completa del detector
    print("\n--- Prueba completa del sistema ---\n")
    
    try:
        from pose_detector import PoseDetector
        
        detector = PoseDetector()
        print(" PoseDetector: Clase inicializada correctamente")
        detector.close()
        print(" PoseDetector: Recursos liberados correctamente")
        
    except Exception as e:
        print(f" PoseDetector: Error - {e}")
        todas_instaladas = False
    
    # Resumen
    print("\n" + "="*70)
    
    if todas_instaladas:
        print(" ¡INSTALACIÓN COMPLETA Y FUNCIONAL!")
        print("\nPuedes comenzar a usar el detector de poses:")
        print("  python ejemplo_uso.py")
    else:
        print(" INSTALACIÓN INCOMPLETA")
        print("\nPor favor, instala las dependencias faltantes:")
        print("  pip install -r requirements.txt")
    
    print("="*70)
    
    # Información adicional
    print("\n--- Información del sistema ---\n")
    print(f"Sistema operativo: {sys.platform}")
    print(f"Versión de Python: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    
    # Verificar memoria disponible
    try:
        import psutil
        memoria = psutil.virtual_memory()
        print(f"Memoria RAM total: {memoria.total / (1024**3):.2f} GB")
        print(f"Memoria RAM disponible: {memoria.available / (1024**3):.2f} GB")
    except ImportError:
        print("psutil no disponible (opcional)")
    
    print("\n" + "="*70)
    
    return todas_instaladas


if __name__ == "__main__":
    exito = verificar_instalacion()
    sys.exit(0 if exito else 1)
