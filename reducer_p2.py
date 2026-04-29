resultadoMapper1 = open("./resultadoMapper1_p2.csv", encoding="utf-8").read()
try:
    resultadoMapper2 = open("./resultadoMapper2_p2.csv", encoding="utf-8").read()
except:
    resultadoMapper2 = ""
    
if resultadoMapper2 != "":
    unionResultados = resultadoMapper1 + "\n" + resultadoMapper2
else:
    unionResultados = resultadoMapper1

consolidado = {}

for linea in unionResultados.splitlines():
    if not linea.strip(): continue
    alimento = linea.split(";")[0]
    valor = linea.split(";")[1]
    
    if alimento not in consolidado:
        consolidado[alimento] = 0.0
        
    consolidado[alimento] = consolidado[alimento] + float(valor)

print(consolidado)

alimentoMayor = "0"
mayorValor = -1.0

for clave in consolidado:
    if consolidado[clave] > mayorValor:
        alimentoMayor = clave
        mayorValor = consolidado[clave]

resultado = "El alimento con mayor cantidad de vitamina C fue "+ alimentoMayor + " con " + str(mayorValor)

print(resultado)

archivo = open("resultadoFinal_p2.txt", "w", encoding="utf-8")
archivo.write(resultado)
archivo.close()
