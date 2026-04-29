resultadoMapper1 = open("./resultadoMapper5_p1.csv", encoding="utf-8").read()
try:
    resultadoMapper2 = open("./resultadoMapper5_p2.csv", encoding="utf-8").read()
except:
    resultadoMapper2 = ""
    
if resultadoMapper2 != "":
    unionResultados = resultadoMapper1 + "\n" + resultadoMapper2
else:
    unionResultados = resultadoMapper1

alimentos_filtrados = []

for linea in unionResultados.splitlines():
    if not linea.strip(): continue
    
    alimento = linea.split(";")[0]
    
    
    if alimento not in alimentos_filtrados:
        alimentos_filtrados.append(alimento)

resultado = "Los alimentos con mas de 1 mg de hierro y menos de 3 g de grasas son:\n"
for alimento in alimentos_filtrados:
    resultado += "- " + alimento + "\n"

print(resultado)

archivo = open("resultadoFinal_p5.txt", "w", encoding="utf-8")
archivo.write(resultado)
archivo.close()