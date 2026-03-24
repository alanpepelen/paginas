import os

nombre_carpeta = "mis_documentos"

if not os.path.exists(nombre_carpeta):
    os.makedirs(nombre_carpeta)

texto_dentro = "Este es el contenido del documento número "

for i in range(1, 6):
    nombre_archivo = f"archivo_{i}.txt"
    ruta_completa = os.path.join(nombre_carpeta, nombre_archivo)
    
    with open(ruta_completa, "w") as archivo:
        archivo.write(f"{texto_dentro}{i}")
    
    print(f"Creado: {nombre_archivo}")

print("\n¡Proceso completado con éxito!")