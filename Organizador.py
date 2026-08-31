"""
Organizador de archivos de una carpeta.

Este programa tiene como función organizar los archivos sueltos de una carpeta a elección, organizandolos en 
carpetas correspondientes a la categoria que pertenezca cada uno (basandose en su extensión).

"""


import os
import shutil

movidos = 0

contador = {}

#Ayuda al programa a saber en que carpeta meter cada extensión. Es modificable y adaptable.
diccionario_configuracion = {
".rar": "Comprimidos",
".zip": "Comprimidos",
".png": "Imagenes",
".jpeg": "Imagenes",
".jpg": "Imagenes",
".mp4": "Videos",
".wav": "Audios",
".mp3": "Audios",
".docx": "Archivos de texto",
".avi": "Videos",
".pdf": "Documentos",
".txt": "Archivos de texto",
".exe": "Programas" 
}

ruta = input("Por favor, ingrese una ruta: ")

while not os.path.isdir(ruta):
    print("La ruta escrita es invalida!")
    ruta = input("Por favor, ingrese una ruta: ")
    
archivos = os.listdir(ruta)

for archivo in archivos:
    if os.path.isfile(os.path.join(ruta, archivo)):
        archivo_dividido = os.path.splitext(archivo)
        extension = archivo_dividido[1]
        #Si la extensión del archivo no esta incluida en el diccionario configuración, lo mete a la carpeta "Otros".
        categoria = diccionario_configuracion.get(extension, "Otros")
        #Crea una carpeta con el nombre de la categoria del archivo, en caso de que no exista aún.
        os.makedirs(os.path.join(ruta, categoria), exist_ok=True)
        nueva_ruta = os.path.join(ruta, archivo)
        #Intenta mover el archivo, si por algún motivo no es posible, sigue con el siguiente archivo.
        try:
            shutil.move(nueva_ruta, os.path.join(ruta, categoria))
            movidos = movidos + 1
            contador[categoria] = contador.get(categoria, 0) + 1
        except OSError as e:
            print(f"Error: {e}")
        
            
print(f"El programa movió {movidos} archivos")

for clave, valor in contador.items():
    print(f"{valor} archivos fueron movidos a la carpeta {clave}")