import matplotlib.pyplot as plt
import numpy as np

r = 2.5
n = 50
x0 = 0.5
valoresx = [x0]

for n in range (n):
    xsiguiente = r*valoresx[-1]*(1-valoresx[-1])
    valoresx.append(xsiguiente)

nvalores = range(len(valoresx))
plt.plot(nvalores, valoresx, marker='o', color = "blue", label= r'X_{n+1} = rX_n(1-X_n)')

plt.title(r'Iteraciones de X_{n+1} = rX_n(1-X_n) con r = %.2f' % r)
plt.xlabel('n(iteracion)')
plt.ylabel(r'x_n')
plt.grid(True)
plt.legend()

plt.ylim(0, 1)

plt.show()

#¿Que pasa con x_n si r = 2.5?
#Converge a un punto fijo estable
#¿Que pasa con r = 3.2?
#El sistema entra en un regimen de ciclo periodico, osialando en 2 valores diferentes sin estabilizarse en un unico numero
#¿Que ocurre con r = 3.8?
# El sistema esta en la region de caos 
