import os
import shutil

# Rutas base
project_dir = './freedomtech'

# Carpetas origen (las que usamos en el script anterior)
source_images = './images/labels'        # Imágenes ya filtradas
source_labels = './images/validations'   # Etiquetas .txt

# Carpetas destino dentro de freedomtech
dest_images_train = os.path.join(project_dir, 'images', 'training')
dest_labels_train = os.path.join(project_dir, 'labels', 'training')
dest_images_val = os.path.join(project_dir, 'images', 'validation')
dest_labels_val = os.path.join(project_dir, 'labels', 'validation')

# Crear estructura de carpetas si no existe
for folder in [dest_images_train, dest_labels_train, dest_images_val, dest_labels_val]:
    os.makedirs(folder, exist_ok=True)

# Copiar imágenes a carpeta "images/training"
for file in os.listdir(source_images):
    src = os.path.join(source_images, file)
    if os.path.isfile(src):
        shutil.copy2(src, dest_images_train)
        print(f"Imagen copiada a training: {file}")

# Copiar etiquetas a carpeta "labels/training"
for file in os.listdir(source_labels):
    if file.endswith('.txt'):
        src = os.path.join(source_labels, file)
        shutil.copy2(src, dest_labels_train)
        print(f"Etiqueta copiada a training: {file}")

# OPCIONAL: Si quieres que las mismas imágenes y etiquetas también vayan a "validation"
# (esto se haría si quieres duplicar datos o si estás armando validación manualmente)
for file in os.listdir(source_images):
    src = os.path.join(source_images, file)
    if os.path.isfile(src):
        shutil.copy2(src, dest_images_val)
        print(f"Imagen copiada a validation: {file}")

for file in os.listdir(source_labels):
    if file.endswith('.txt'):
        src = os.path.join(source_labels, file)
        shutil.copy2(src, dest_labels_val)
        print(f"Etiqueta copiada a validation: {file}")

print("✅ Proceso de copiado completado.")
