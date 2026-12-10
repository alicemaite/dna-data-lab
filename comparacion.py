# Lectura del archivo FASTA y almacenamiento de las secuencias
secuencias = {}
identificador = None

with open("secuencias.fasta", "r") as archivo:
    for linea in archivo:
        linea = linea.strip()

        # Ignorar líneas vacías
        if not linea:
            continue

        if linea.startswith(">"):
            identificador = linea[1:]
        else:
            secuencias[identificador] = linea

# Contar las diferencias entre dos secuencias de igual longitud
def comparar_secuencias(secuencia1, secuencia2):
    if len(secuencia1) == len(secuencia2):
        diferencias = 0
        for i in range(len(secuencia1)):
            if secuencia1[i] != secuencia2[i]:
                diferencias += 1
        return diferencias

# Calcular el porcentaje de coincidencia entre dos secuencias
def calcular_identidad(secuencia1, secuencia2):
    diferencias = comparar_secuencias(secuencia1, secuencia2)
    longitud = len(secuencia1)

    # Evitar el cálculo si las longitudes son distintas o las secuencias están vacías
    if diferencias is None or longitud == 0:
        return None

    return (longitud - diferencias) * 100 / longitud

identificadores = list(secuencias.keys())

# Generación del archivo de comparaciones en formato Markdown
with open("comparaciones.md", "w", encoding="utf-8") as archivo:
    archivo.write("# Comparación de secuencias de ADN\n\n")

    archivo.write("| Secuencia 1 | Secuencia 2 | Diferencias | Identidad (%) |\n")
    archivo.write("|---|---|---|---|\n")

    # Recorrer todos los pares sin repetir comparaciones
    for i in range(len(identificadores)):
        for j in range(i + 1, len(identificadores)):
            id1 = identificadores[i]
            id2 = identificadores[j]

            secuencia1 = secuencias[id1]
            secuencia2 = secuencias[id2]

            diferencias = comparar_secuencias(secuencia1, secuencia2)
            identidad = calcular_identidad(secuencia1, secuencia2)

            # Distinguir los casos en los que no se puede calcular la identidad
            if identidad is None:
                archivo.write(f"| {id1} | {id2} | No comparable | - |\n")
            else:
                archivo.write(f"| {id1} | {id2} | {diferencias} | {identidad:.2f} |\n")
