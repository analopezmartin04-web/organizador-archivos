# =========================
# PROYECTO 3: ORGANIZADOR DE ARCHIVOS
# =========================

import os
import shutil

ruta = input("\nIntroduce la ruta de la carpeta a organizar: ")

if os.path.exists(ruta):
    for archivo in os.listdir(ruta):
        ruta_completa = os.path.join(ruta, archivo)

        if os.path.isfile(ruta_completa):
            extension = archivo.split(".")[-1]
            carpeta_destino = os.path.join(ruta, extension)

            if not os.path.exists(carpeta_destino):
                os.makedirs(carpeta_destino)

            shutil.move(ruta_completa, os.path.join(carpeta_destino, archivo))

    print("Archivos organizados correctamente")
else:
    print("La ruta no existe")
