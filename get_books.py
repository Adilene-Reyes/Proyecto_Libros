import os #Importa el módulo OS (Sistema Operativo) para trabajar con directorios y rutas
import requests #Importa librería para descargar contenido web
from bs4 import BeautifulSoup #Importa BeautifulSoup para extraer datos de HTML

#Definición de la función que acepta n, puede ser un número o lista de números
#regresa una tupla con dos listas de strings (links y títulos)
def get_links(n: int | list[int] = -1) -> tuple[ list[str], list[str] ]:
    """Obtiene los urls y los nombres de los libros del proyecto de Gutenberg
    deseados.

    Los libros se encuentran en formato txt bajo la sección descargados
    frecuentemente en:
        https://www.gutenberg.org/browse/scores/top.

    Los números `n` deben corresponder a los números en esta lista (empezando
    con uno).

    Parameters
    ----------
    n : int | list[int], optional
        Un entero o lista de enteros con los números de libros deseados.
        Escoge -1 (default) si se desean todos los libros.

    Returns
    -------
    links : list[str]
        Ligas a los archivos txt de los libros.
    titles : list[str]
        Títulos de los libros.
    """
    # URL para los libros
    url = "https://www.gutenberg.org/browse/scores/top"
    # Inicializamos lo que debe regresar la funcion
    links = []  #"Guardar URL's"
    titles = []  #Guardar nombres de los libros
    # Coso para que no nos bloquee el navegador (User-Agent)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try: #petición HTTP para obtener el HTML de la página
        response = requests.get(url, headers = headers) 
        #Si hay error en la petición, lanza una excepción
        response.raise_for_status()
        # Parsear / Usa BeautifulSoup para analizar el HTML
        parser = BeautifulSoup(response.text, 'html.parser') 
        # Buscamos todas las etiquetas <a>
        etiquetas = parser.find_all("a") #convierte n 'a' conjunto si es lista
        contador_libros_validos = 0 #cuenta cuantos libros se han encontrado
        if isinstance(n, (list, range)): #Si n es una lista o rango, lo convierte a conjunto (set)
            n = set(n)
        # Creamos un conjunto para guardar ids y que estas no se repitan
        ids_vistos = set()
        for enlace in etiquetas: #Itera sobre cada etiqueta <a> encontrada
            direccion_libro = enlace.get("href", "") #Obtiene el atributo href (la URL del enlace), o cadena vacía si no existe
            # Filtramos el contenenido para que solo sea de esa pagina
            if direccion_libro.startswith("/ebooks/"): #solo enlaces que sean de libros
                book_id = direccion_libro.split("/")[-1] #Extrae el ID del libro 
                # Solo contamos el libro si confirmamos que tiene un ID numerico y la id no ha sido vista
                if book_id.isdigit() and book_id not in ids_vistos: #Verifica que sea un número válido / Evita contar duplicados / Guardar para no volverlo a contar
                    ids_vistos.add(book_id)  # Guardamos el ID para no volverlo a contar
                    contador_libros_validos += 1 # Aumentamos el contador de libros validos
                    # Esto es para saber cuantos libros descargar, es decir si es -1 los descarga todos y si pone otro numero pues esos descarga (rangos tambien), ojito ahi
                    # Si n es un número, descargamos hasta ese número || O || Si n es un conjunto, solo descargamos los libros en esas posiciones
                    if n == -1 or (isinstance(n, int) and contador_libros_validos <= n) or (isinstance(n, set) and contador_libros_validos in n):   
                        # Generamos el URL necesario para la descarga
                        txt_url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
                        # Guardamos el titulo del libro
                        titulo_libro = enlace.get_text(strip = True) #Extrae el título
                        # Eliminar caracteres especiales de los titulos
                        titulo_limpio = "".join(caracter for caracter in titulo_libro if caracter.isalnum() or caracter in "._- ").rstrip()
                        titulo_libro = f"{titulo_limpio[:50]}.txt"  #Limita el nombre a 50 caracteres máximo
                        #Agrega el URL y título a las listas
                        links.append(txt_url)
                        titles.append(titulo_libro)
    #Si hay error en la conexión, imprime :
    except requests.exceptions.RequestException as e:
        print("wrong url for Gutenberg project")
    #Devuelve las dos listas con los URLs y títulos encontrados
    return links, titles

def download_file(url, name, directory): #Descarga un archivo de un URL y lo guarda localmente
    """Guarda un archivo que se encuentra en un `url` bajo el nombre que demos
    en `name` en el directorio deseado.
    """
    # Verifica si la carpeta existe y Crea el directorio si no existe
    if not os.path.exists(directory):
        os.makedirs(directory)
        
    ruta_completa = os.path.join(directory, name) #Combina la ruta del directorio con el nombre del archivo
    
    try:
        # Direccion principal
        response = requests.get(url, stream=True) #Descarga el archivo en fragmentos
        
        # Esto es por si falla la primera URL
        if response.status_code == 404: #Si el URL no existe, intenta una URL alternativa
            #Obtenemos el ID del libro directamente desde la URL
            book_id = url.split("/")[-2] 
            
            # Creamos una URL de respaldo (es como el de la primera funcion)
            url_respaldo = f"https://gutenberg.org{book_id}/{book_id}-0.txt" #Construye una URL de respaldo con formato diferente
            
            # Reintentamos la petición con la nueva dirección
            response = requests.get(url_respaldo, stream=True)
            
        # Si ambos intentos fallan, este coso dara error para asi poder ir al except
        response.raise_for_status() 
        
        # Si la descarga es exitosa, guardamos el archivo por fragmentos
        with open(ruta_completa, mode='wb') as file: #Abre el archivo en modo escritura binaria
            #Itera sobre el archivo en fragmentos de 10KB
            for chunk in response.iter_content(chunk_size=10 * 1024):  # 10kb chunks 
                file.write(chunk) # Escribe cada fragmento en el archivo
        print(f"Downloaded file: {ruta_completa}") #Confirmación de la descarga

    #Si falla la descarga, imprime un mensaje de error
    except requests.exceptions.RequestException:
        print(f"No se pudo descargar en ningún formato: {name}")

def store_files(links, names, directory='./'):
    """Guarda cada liga de la lista de ligas `links` en la computadora
    utilizando el directorio deseado y cada uno de los nombres en names.
    """
    for url, name in zip(links, names): #Empareja cada URL con su nombre correspondiente
        download_file(url, name, directory) #Llama a download file  para cada pareja URL-nombre

def main(n = -1, directory='./'):
    links, titles = get_links(n) #Obtiene los links y títulos con get_links()
    store_files(links, titles, directory) #Los descarga en el directorio especificado 
    print("Done")

if __name__ == '__main__': #Solo ejecuta este código si el script se corre directamente 
    directory = 'Books/' # Define la carpeta donde guardar los libros
    n = range(1) # Esto se puede modificar si queremos, es la cantidad de libros a descargar (tambien puede ser rangos)
    main(n, directory) #Ejecuta la función principal

# *************************************** RESUMEN ***********************************************
# Descripcion: Descarga libros de texto de Gutenberg
# 1.- get_links():
#       Accede a la página de libros más descargados de Gutenberg
#       Extrae los URLs de los archivos TXT y los títulos
#       Permite seleccionar cuáles descargar (todos, una cantidad específica, o números exactos)
# 2.- download_file():
#       Descarga cada archivo desde internet
#       Si una URL falla, intenta una alternativa
#       Guarda el archivo en el directorio especificado
#3.- store_files()
#       Coordina la descarga de múltiples archivos
#       Empareja cada URL con su nombre
#4.- main()
#       Orquesta todo el proceso: obtiene los datos → descarga los archivos → termina

