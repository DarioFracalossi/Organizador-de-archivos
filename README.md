# Organizador de archivos

### Descripción breve

Este programa tiene como función organizar los archivos sueltos de una carpeta a elección, cuya ruta es ingresada por el usuario, organizandolos en carpetas correspondientes a la categoria que pertenezca cada uno (basandose en su extensión).

### Caracteristicas del programa

Está programado para soportar distintas extensiones. Aunque es facilmente modificable para adaptarse a las necesidades del usuario, modificando el diccionario de configuración (diccionario_configuración). En caso de que un archivo no pueda ser movido de lugar, se informará el error y seguirá con el siguiente, sin estropear la organización entera.

Lista de extensión soportadas de base:

- .rar 
- .zip 
- .png
- .jpg
- .jpeg
- .mp4
- .wav
- .mp3
- .docx
- .avi
- .pdf
- .txt 
- .exe 

### Requisitos de ejecución

Como requisito primordial, require utilizar Python 3.10+.

### Como usarlo

Para correr el programa es necesario entrar a la carpeta que se quiere organizar y copiar la ruta, para luego pegarla en la consola al ejecutar. Con abrir el archivo Organizador.py y presionar el boton Run, es más que suficiente.

### Como personalizar

Si el usuario quiere personalizar el script de manera manual, para quitar/agregar extensiones y/o carpetas posibles, deberá modificar el diccionario de configuración. Tener en cuenta que cada par clave -> valor, ayuda a identificar que extensión ira a cada carpeta. En caso de querer modificar el destino de aquellos archivos cuya extensión no está comprendida en el diccionario de configuración, se debé modificar el segundo argumento del método .get() en la línea donde se busca la categoría, luego de "extensión, ".

### Ejemplo de salida

```
El programa movió 13 archivos
2 archivos fueron movidos a la carpeta Archivos de texto
2 archivos fueron movidos a la carpeta Audios
1 archivos fueron movidos a la carpeta Programas
1 archivos fueron movidos a la carpeta Otros
1 archivos fueron movidos a la carpeta Documentos
2 archivos fueron movidos a la carpeta Comprimidos
2 archivos fueron movidos a la carpeta Imagenes
2 archivos fueron movidos a la carpeta Videos