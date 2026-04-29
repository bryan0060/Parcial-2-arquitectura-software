lineas = open("./DatasetParte2.csv", encoding="utf-8").read().splitlines()

consolidado = {}

for linea in lineas:
    cols = linea.split(";")
    if len(cols) > 10:
        alimento = cols[0].strip()
        suma_vitaminas = 0.0
        
        for i in range(6, 11):
            valor = cols[i].strip()
            if valor == "-" or valor == "":
                valor = "0"
            
            suma_vitaminas += float(valor.replace(",", "."))
            
        consolidado[alimento] = suma_vitaminas

resultado = ""

for clave in consolidado:
    resultado = resultado + str(clave) + ";" + str(consolidado[clave]) + "\n"

archivo = open("resultadoMapper4_p2.csv", "w", encoding="utf-8")
if len(resultado) > 0:
    archivo.write(resultado[:-1])
archivo.close()