from ultralytics import YOLO
from PIL import Image
import io

# Loads the lightweight YOLOv8 nano model automatically
model = YOLO("yolov8n.pt")

def analyze_image(image_bytes: bytes) -> int:
    """Runs YOLOv8 and counts detected objects (boats/bottles proxy for pollution)."""
    try:
        image = Image.open(io.BytesIO(image_bytes))
        results = model(image)
        
        detected_count = 0
        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                # COCO classes: 8 (boat), 39 (bottle/plastic proxy)
                if cls_id in [8, 39]: 
                    detected_count += 1
                    
        # Fallback for demo purposes: count anything if specific classes aren't found
        if detected_count == 0 and len(results[0].boxes) > 0:
            detected_count = len(results[0].boxes)

        return detected_count
    except Exception as e:
        print(f"YOLO Error: {e}")
        return 0