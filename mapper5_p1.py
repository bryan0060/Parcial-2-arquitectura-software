## Lectura del archivo
lineas = open("./DatasetParte1.csv", encoding="utf-8").read().splitlines()

consolidado = {}

for linea in lineas:
    cols = linea.split(";")
    if len(cols) > 5:
        alimento = cols[0].strip()
        grasas = cols[3].strip()
        hierro = cols[5].strip()
        
        if grasas == "-" or grasas == "": grasas = "0"
        if hierro == "-" or hierro == "": hierro = "0"
        
        if float(hierro.replace(",", ".")) > 1.0 and float(grasas.replace(",", ".")) < 3.0:
            consolidado[alimento] = "cumple"

resultado = ""

for clave in consolidado:
    resultado = resultado + str(clave) + ";" + str(consolidado[clave]) + "\n"

archivo = open("resultadoMapper5_p1.csv", "w", encoding="utf-8")
if len(resultado) > 0:
    archivo.write(resultado[:-1])
archivo.close()