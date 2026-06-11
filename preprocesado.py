def limpiar_linea(linea, caracteres_especiales): #ingresa Un string con texto / Un iterable con caracteres a eliminar 
    """Esta función toma una línea de texto (str) y un iterable de caracteres
    especiales y regresa la línea sin dichos caracteres (.,?!*/).

    """
    #for caracter in linea: Itera sobre cada carácter en la línea   
    #if caracter not in caracteres_especiales: Filtra caracteres (solo deja los normales, sin !, etc)
    #une todos los caracteres en un solo string
    linea_limpia = "".join(caracter for caracter in linea if caracter not in caracteres_especiales)
    return linea_limpia

def limpiar_tokens(tokens, stopwords): #tokens: Lista de palabras / stopwords: Iterable con palabras comunes a eliminar
    """Esta función recibe una lista de palabras (`tokens`) y elimina aquellas
    que se encuentren en el iterable `stopwords` modificando la lista original.
    (regresa lista de palabras sin stopwords)

    """
    # Usamos el [:] para modificar la lista original internamente
    # for token in tokens: Itera sobre cada palabra
    # if token not in stopwords: Filtra stopwords
    # tokens[:] = [...]: Modifica la lista original
    tokens[:] = [token for token in tokens if token not in stopwords]
    return tokens #regresa la lista sin las palabras comunes

def preprocesar_linea(linea, caracteres_especiales, stopwords) -> list[str]:
    # linea: Línea de texto a procesar
    # caracteres_especiales: Caracteres a eliminar
    # stopwords: Palabras comunes a eliminar
    """Limpia una línea de texto regresando tokens  limpios. La limpieza debe
    considerar eliminar espacios blancos al principio y final de la línea,
    convertir a minúsculas, eliminar caracteres especiales, crear tokens y
    eliminar stopwords en estos tokens.

    Esta función debe aplicar las funciones anteriores donde sea necesario.
    Debe regresar tokens limpios (lista de strings).

    """
    # eliminar espacios blancos al principio y final de la línea
    linea_limpia = linea.strip()
    # convierte la linea a minúsculas
    linea_limpia = linea_limpia.lower()
    # elimina los caracteres especiales
    linea_limpia = limpiar_linea(linea_limpia, caracteres_especiales)
    # obten tokens: cada palabra debe aparecer como un elemento de una lista
    tokens = linea_limpia.split()
    # limpia la lista de tokens
    tokens = limpiar_tokens(tokens, stopwords)
    return tokens #lista de palabras limpias (sin las comunes)

def leer_libro(filename) -> list[str]:
    """Dado el nombre de un archivo debe leer cada línea, agregando aquellas
    que no esten vacías a una lista, es decir, debe regresar una lista cuyos
    elementos son las líneas no vacías del libro (el primer elemento es la
    primer línea no vacía y así sucesivamente).

    """
    # Inicializamos el libro en lista vacia
    libro = []
    # Abrimos el archivo, la r es para modo lectura
    #"./Books/" + filename: Construye la ruta completa
    with open("./Books/" + filename, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea_limpia = linea.strip()
            # Si la linea no esta vacia pues la agregamos a la lista
            if linea_limpia:
                libro.append(linea_limpia)
    return libro

def preprocesar_libro( #libro: Lista de líneas (obtenida de leer_libro())
        # caracteres_especiales: Caracteres a eliminar
        # stopwords: Palabras comunes a eliminar
    libro: list[str], caracteres_especiales, stopwords
) -> dict[str, int]:
    """Regresa un diccionario de palabras relevantes del libro como llaves
    (los tokens limpios) y sus respectivas frecuencias como valores. Por
    ejemplo, puede regresar:
        {'shrek': 55, 'fiona': 43, 'caminando': 8}

    Para hacer esto, aplica `preprocesar_linea` a cada linea del `libro`
    agregando cada token limpio al diccionario si la palabra no existe o
    aumentado el contador de palabras correspondiente en caso contrario.

    El libro consiste en una lista con las líneas de este.

    El módulo string de la librería estándar de python contiene estos
    caracteres si los desean. Los incluyo al principio de su código.
    """
    # La siguiente línea puede serte de ayuda
    # from string import punctuation

    # Inicializamos las frecuencias como un diccionario vacio
    frecuencias = {}
    # Aplicamos el preprocesar linea a cada linea del libro
    for linea in libro: #preprocesar_linea(...): Obtiene palabras limpias de la línea
        tokens_limpios = preprocesar_linea(linea, caracteres_especiales, stopwords)
        # Se suman las frecuencias al diccionario
        for token in tokens_limpios: #Itera sobre cada palabra
            frecuencias[token] = frecuencias.get(token, 0) + 1      
    return frecuencias


# ************************************* PREPROCESADO.PY ********************************
# Descripción: Funciones para limpiar y procesar texto de libros, preparándolo para 
#              análisis de frecuencia de palabras.
# Flujo:
#   Texto crudo
#      ↓
#   limpiar_linea()
#   ├─ Elimina puntuación
#       ↓
#   limpiar_tokens()
#   |──Elimina palabras comunes
#       ↓
#   preprocesar_linea()
#   ├─ Elimina espacios
#   ├─ Convierte a minúsculas
#   ├─ Limpia caracteres especiales
#   ├─ Divide en palabras
#   ├─ Elimina stopwords
#       ↓
#   Palabras limpias
#       ↓
#   preprocesar_libro()
#   ├─ Procesa cada línea
#   ├─ Cuenta frecuencias
#     ↓
#   Diccionario de frecuencias 
#  ///////////////////////////////// QUE HACE /////////////////////////////////////
# Normalización: Espacios, mayúsculas/minúsculas
# Limpieza: Elimina puntuación y caracteres especiales
# Filtrado: Elimina palabras comunes (stopwords)
# Tokenización: Divide en palabras individuales
# Análisis: Cuenta frecuencias de palabras 
#