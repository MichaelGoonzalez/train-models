import os
import shutil

# Rutas
base_dir = './images'
validation_dir = os.path.join(base_dir, 'validations')
output_dir = os.path.join(base_dir, 'labels')

# Crear carpeta de salida si no existe
os.makedirs(output_dir, exist_ok=True)

# Obtener todos los nombres base de los archivos etiquetados (.txt)
labeled_images = [os.path.splitext(f)[0] for f in os.listdir(validation_dir) if f.endswith('.txt')]

# Copiar imágenes correspondientes a la carpeta labels
for name in labeled_images:
    image_name = name + '.jpg'
    src_path = os.path.join(base_dir, image_name)
    dest_path = os.path.join(output_dir, image_name)

    if os.path.exists(src_path):
        shutil.copy2(src_path, dest_path)
        print(f"Copiado: {image_name}")
    else:
        print(f"Imagen no encontrada: {image_name}")

print("Proceso finalizado.")
