from ultralytics import YOLO
import os

# Rutas
model_path = './yolo11n.pt'
data_path = '../freedomtech/data.yml'
output_path = './prueba1.pt'

# Verificaciones
if not os.path.exists(data_path):
    print(f"Error: El archivo de datos {data_path} no existe.")
    exit()

if not os.path.exists(model_path):
    print(f"Error: El modelo {model_path} no existe.")
    exit()

# Entrenamiento optimizado para generalización
def main():
    model = YOLO(model_path)

    model.train(
    data=data_path,
    epochs=100,
    imgsz=800,
    cache=True,
    batch=16,
    mosaic=1.0,          # Aumenta la mezcla para más variedad de posiciones
    flipud=0.0,
    fliplr=0.5,
    scale=0.6,
    degrees=15,          # Un poco más de rotación
    shear=5,
    perspective=0.002,
    hsv_h=0.003,
    hsv_s=0.2,
    hsv_v=0.3,
    plots=True,
    name="paquetes_banda",
    exist_ok=True
)


    model.save(output_path)
    print(f"✅ Modelo actualizado guardado en {output_path}")

if __name__ == '__main__':
    main()
