import preprocesado #da acceso a funciones como leer_libro() y preprocesar_libro()
import nltk #Tiene funciones para descargar recursos como stopwords
from nltk.corpus import stopwords

# filename: Parámetro que es el nombre del archivo a procesar
# -> dict[str, int]: La función retorna un diccionario, Las llaves son strings (palabras), Los valores son enteros (frecuencias)
def main(filename: str) -> dict[str, int]:
    # Definir lista con caracteres especiales.
    # Utilizar los caracteres dados por `punctuation` en la librería `string`
    from string import punctuation
    caracteres_especiales = punctuation
    # Definir lista con stopwords
    # Utilizar los stopword en inglés dados en la librería nltk (como vimos en
    # clase).
    # stopwords = ...
    # Descargar los stopwords
    try:
        nltk.data.find('corpora/stopwords') #Busca si ya estan descargados y si lo esta, pues continua normal
    except LookupError:
        nltk.download('stopwords') #Si no estan descargados pues los instala
    stopwords_english = set(stopwords.words('english')) # obtiene la lista de stopwords en ingles
    stopwords_spanish = set(stopwords.words('spanish')) # lo mismo en español
    mis_stopwords = stopwords_english | stopwords_spanish #Unimos ambos conjuntos
    # se unen para no perder información, porque puede ser que esten mezcladas

    # Leer el libro utilizando función correspondiente del módulo `preprocesado`
    libro_lineas = preprocesado.leer_libro(filename)
    # Preprocesar el libro obteniendo un diccionario de palabras relevantes y
    # sus frecuencias y retornar este resultado.
    # Debes utilizar el método correspondiente en `preprocesado`.
    # Luego se llama a la función que procesa el libro
    # 1.- lista de líneas, 2.- signos de puntuaciona  eliminar, 3.- palabras comunes a eliminar
    frecuencias = preprocesado.preprocesar_libro(libro_lineas, caracteres_especiales, mis_stopwords)
    return frecuencias # regresa un diccionario con palabras y sus frecuencias

if __name__ == '__main__': #solo se ejecuta si el script funciono bien
    # Definir a continuación `filename`
    # filename = ...
    filename = "Moby Dick Or The Whale by Herman Melville 4447.txt"
    # Ahora descomenta la línea de abajo
    frecuencias = main(filename) # Llama la función principal con el nombre del archivo
    for palabra in list(frecuencias.keys())[:200]:
        print(f"{palabra}: {frecuencias[palabra]}") # regresa un diccioanrio de frecuencias
    # Una vez llenado el módulo preprocesado y este script, puedes ejecutarlo
    # escribiendo en la terminal
    # python procesar_texto

# ****************************** PROCESAR_TEXTO.PY ****************************************
# Descripción: Es el script ejecutable que coordina todo el procesamiento de un libro 
# para obtener un análisis de frecuencia de palabras.
# 
# Ejecución:
# 1. Usuario ejecuta: python procesar_texto.py
#                ↓
# 2. Se define el nombre del archivo: "Moby Dick Or The Whale by Herman Melville 4447.txt"
#                ↓
# 3. Se ejecuta main(filename):
#    ├─ Importa caracteres especiales (puntuación)
#    ├─ Verifica/descarga stopwords NLTK
#    ├─ Obtiene stopwords en inglés y español
#    ├─ Lee el libro (preprocesado.leer_libro)
#    ├─ Procesa el libro (preprocesado.preprocesar_libro)
#    └─ Retorna diccionario de frecuencias
#                ↓
# 4. Se muestran las 200 palabras más frecuentes:
#    ├─ call: 125
#    ├─ white: 87
#    ├─ whale: 56
#    └─ ...  
# ///////////////////////////// QUE HACE ///////////////////////////////
# Automatización: Descarga stopwords si no existen
# Multiidioma: Usa stopwords en inglés Y español
# Modularidad: Utiliza funciones de preprocesado.py
# Seguridad: Usa try/except para manejar errores
# Eficiencia: Convierte listas a conjuntos para búsquedas rápidas