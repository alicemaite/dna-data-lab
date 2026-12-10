# Lectura del archivo FASTA y almacenamiento de las secuencias
secuencias = {}
identificador = None

with open("secuencias.fasta", "r") as archivo:
    for linea in archivo:
        linea = linea.strip()

        # Ignorar líneas vacías
        if not linea:
            continue

        # Distinguir el identificador de la secuencia de ADN
        if linea.startswith(">"):
            identificador = linea[1:]

            # Inicializar la secuencia al encontrar su identificador
            secuencias[identificador] = ""
        else:
            # Concatenar las bases si la secuencia ocupa varias líneas
            secuencias[identificador] += linea


# Funciones para el análisis de las secuencias

def calcular_longitud(secuencia):
    return len(secuencia)


def calcular_frecuencias(secuencia):
    frecuencias = {}

    for base in "ATCG":
        frecuencias[base] = secuencia.count(base)

    return frecuencias


def calcular_gc(secuencia):
    longitud = calcular_longitud(secuencia)
    frecuencias = calcular_frecuencias(secuencia)

    # Evitar la división por cero si la secuencia está vacía
    if longitud != 0:
        return (frecuencias["C"] + frecuencias["G"]) * 100 / longitud

# Verificar que la secuencia no esté vacía y contenga solo bases válidas
def validar_secuencia(secuencia):
    if len(secuencia) != 0:
        for base in secuencia:
            if base not in "ATGC":
                return False
        return True
    return False


# Generación del archivo de resultados en formato Markdown
with open("resultados.md", "w", encoding="utf-8") as archivo:
    archivo.write("# Resultados del análisis\n\n")

    archivo.write("| Secuencia | Longitud | A | T | C | G | GC (%) |\n")
    archivo.write("|---|---|---|---|---|---|---|\n")

    # Analizar cada secuencia y agregar una fila a la tabla
    for identificador, secuencia in secuencias.items():
        # Omitir las secuencias inválidas antes de realizar el análisis
        if not validar_secuencia(secuencia):
            print(f"Advertencia: {identificador} no es válida.")
            continue
        longitud = calcular_longitud(secuencia)
        frecuencias = calcular_frecuencias(secuencia)
        gc = calcular_gc(secuencia)

        archivo.write(f"| {identificador} | {longitud} | {frecuencias['A']} | {frecuencias['T']} | {frecuencias['C']} | {frecuencias['G']} | {gc:.2f} |\n")