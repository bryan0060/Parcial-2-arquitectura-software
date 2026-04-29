## Lectura del archivo
lineas = open("./DatasetParte2.csv", encoding="utf-8").read().splitlines()

consolidado = {}

for linea in lineas:
    cols = linea.split(";")
    if len(cols) > 10:
        alimento = cols[0].strip()
        valor = cols[10].strip()
        if valor == "-" or valor == "":
            valor = "0"
            
        if alimento not in consolidado:
            consolidado[alimento] = 0.0
            
        consolidado[alimento] = consolidado[alimento] + float(valor.replace(",", "."))

print(consolidado)

resultado = ""

for clave in consolidado:
    resultado = resultado + str(clave) + ";" + str(consolidado[clave]) + "\n"

archivo = open("resultadoMapper2_p2.csv", "w", encoding="utf-8")
if len(resultado) > 0:
    archivo.write(resultado[:-1])
archivo.close()
