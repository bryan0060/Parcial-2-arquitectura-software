resultadoMapper1 = open("./resultadoMapper3_p1.csv", encoding="utf-8").read()
try:
    resultadoMapper2 = open("./resultadoMapper3_p2.csv", encoding="utf-8").read()
except:
    resultadoMapper2 = ""
    
if resultadoMapper2 != "":
    unionResultados = resultadoMapper1 + "\n" + resultadoMapper2
else:
    unionResultados = resultadoMapper1

total_final = 0

for linea in unionResultados.splitlines():
    if not linea.strip(): continue
    valor = linea.split(";")[1]
    total_final += int(valor)

resultado = "La cantidad de alimentos con mas de 0.1g de tiamina es: " + str(total_final)

print(resultado)

archivo = open("resultadoFinal_p3.txt", "w", encoding="utf-8")
archivo.write(resultado)
archivo.close()