lineas = open("./DatasetParte1.csv", encoding="utf-8").read().splitlines()

consolidado = {"total_alimentos": 0}

for linea in lineas:
    cols = linea.split(";")
    if len(cols) > 7:
        valor = cols[7].strip()
        if valor == "-" or valor == "":
            valor = "0"
            
        if float(valor.replace(",", ".")) > 0.1:
            consolidado["total_alimentos"] += 1

resultado = "total_alimentos;" + str(consolidado["total_alimentos"]) + "\n"

archivo = open("resultadoMapper3_p1.csv", "w", encoding="utf-8")
if len(resultado) > 0:
    archivo.write(resultado[:-1])
archivo.close()