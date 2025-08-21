import matplotlib.pyplot as plt
import numpy as np

last = 50
n = 200
x0 = 0.5

rvalores = np.linspace(1, 4.5, 1000)
valoresr = []
valoresx = []

for r in rvalores:
    x = x0
    for i in range(n):
        x = r*x*(1-x)
        if i >= (n - last):
            valoresr.append(r)
            valoresx.append(x)

plt.figure(figsize=(8,6))
plt.plot(valoresr, valoresx, '.k', alpha = 0.5)
plt.title("Diagrama Bifurcación")
plt.xlabel("r")
plt.ylabel(r"X_n")
plt.xlim(1, 4.5)
plt.ylim(0, 1)
plt.grid(True)
plt.show()

#Pregunta1:
#¿Donde estan los puntos de bifurcación?
#La primera bifurcación esta al rededor de r = 3.0, la segunda en r = 3.45 y la tercera en r = 3,54 hasta llegar a acumularse cerca de 3.56
#Pregunta2:
#¿En que intervalos aparece el Caos?
#El caos aparece apartir de r = 3,57 aunque hay una "ventada de orden" en r = 3,83
#Pregunta3:
#¿Que significado real puede tener esto?
#El significado es que sistemas simples pueden mostrar comportamientos impredecibles esto refleja como en la naturaleza o en la economia pequeñas variaciones generan grades cambios

#ANALISIS CRITICO
#¿Porque sistemas deterministas pueden generar caos?
#Porque al iterar reglas no lineales pequeñas diferencias iniciales se amplifican produciendo trayectorias impredecibles
#¿Que diferencias encuentras entre orden, homeostasis y caos?
#En el orden el sistema converge a un valor fijo a ciclos impredecibles, en el caos el sistema sigue una dinamica determinista con comportamiento impredecible a largo plazo y la homeostastasis el sistema regula internamiente sus variables para mantener el equilibrio frente a perturbaciones
#Relacion con fenomenos reales:
# Se puede relacionar con los mercados y las poblaciones que pueden colapsar dependiendo tazas de crecimiento y el clima con variaciones sensibles a condiciones inciales