import cv2
import numpy as np
from ultralytics import YOLO
import os
from datetime import datetime

class DetectorService:
    def __init__(self):
        # Load YOLO model
        model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "yolov8n.pt")
        if not os.path.exists(model_path):
            self.model = YOLO("yolov8n.pt")
        else:
            self.model = YOLO(model_path)
            
        self.history = []
        self.counter = 1
        self.last_registered_product = None
        self.last_registered_time = None
        self.pending_product = None
        self.pending_count = 0
        self.empty_frames = 0

        self.target_classes = {
            "laptop": "A1",
            "mouse": "A2",
            "keyboard": "A3",
            "cell phone": "A4",
            "monitor": "A5"
        }
        
    def get_zone(self, product_name: str) -> str:
        return self.target_classes.get(product_name.lower(), "A6")

    def process_image(self, image_bytes: bytes):
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            return None
            
        results = self.model(img)
        
        best_detection = None
        best_conf = 0
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                class_name = self.model.names[cls_id].lower()
                
                # Ignorar a las personas o partes del cuerpo
                if class_name in ["person", "hand"]:
                    continue
                
                # Mapeo de COCO a nuestro dominio logístico para forzar la detección
                if class_name == "tv":
                    class_name = "monitor"
                elif class_name == "remote":
                    class_name = "mouse"
                elif class_name == "book":
                    # Una laptop cerrada a veces es vista como un libro
                    if conf > 0.40:
                        class_name = "laptop"
                    
                is_target = class_name in self.target_classes
                
                # Umbrales tolerantes para cámara en vivo (suele haber ruido o movimiento)
                if class_name == "mouse":
                    threshold = 0.25 # Reducimos para que agarre el mouse
                elif is_target:
                    threshold = 0.30 # Reducimos para laptop, celular, teclado
                else:
                    threshold = 0.55 # Equipos Varios
                
                if conf >= threshold and conf > best_conf:
                    best_conf = conf
                    zone = self.get_zone(class_name)
                    
                    if is_target:
                        product_display = class_name.title()
                        if product_display == "Cell Phone":
                            product_display = "Celular"
                    else:
                        product_display = "Equipos Varios"
                    
                    # Extraer coordenadas para dibujar el recuadro (x1, y1, x2, y2)
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    
                    best_detection = {
                        "product": product_display,
                        "confidence": round(conf, 2),
                        "zone": zone,
                        "box": [x1, y1, x2, y2]
                    }
                    
        if best_detection:
            self.empty_frames = 0
            
            # Filtro anti-parpadeo: Requerimos 2 frames consecutivos iguales para registrarlo
            if self.pending_product == best_detection["product"]:
                self.pending_count += 1
            else:
                self.pending_product = best_detection["product"]
                self.pending_count = 1
            
            if self.pending_count >= 2:
                now = datetime.now()
                should_register = False
                
                # SOLO registrar si el producto es diferente al último registrado
                if self.last_registered_product != best_detection["product"]:
                    should_register = True
                    
                if should_register:
                    history_item = {
                        "id": self.counter,
                        "product": best_detection["product"],
                        "confidence": best_detection["confidence"],
                        "zone": best_detection["zone"],
                        "timestamp": now.strftime("%Y-%m-%d %H:%M:%S")
                    }
                    self.history.append(history_item)
                    self.counter += 1
                    self.last_registered_product = best_detection["product"]
                    self.last_registered_time = now
                    
            return best_detection
            
        else:
            self.empty_frames += 1
            # Tolerancia de 4 segundos sin objeto antes de limpiar la memoria
            # Así, si retiras el objeto por 4 segundos y lo vuelves a poner, se cuenta como NUEVO.
            if self.empty_frames >= 4:
                self.last_registered_product = None
                self.pending_product = None
                self.pending_count = 0

        return {
            "product": "Ninguno",
            "confidence": 0.0,
            "zone": "N/A"
        }
        
    def get_history(self):
        return sorted(self.history, key=lambda x: x["id"], reverse=True)

detector_service = DetectorService()
