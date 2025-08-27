import math

import mult

l1 = []
for i in range(10):
    l1.append(2*i)
print(l1)

l2 = [2*i for i in range(80) if 40 < i > 60]
print(l2)

notas = [10, 8, 9, 6]

l3 = [i**2 for i in notas]
print(l3)

l4 = [i for i in range(1, 100) if i % 2 == 0]
print(l4)

angulos = [4,14, 0, 1,72, 2*3.14]
seno = [math.sin(i) for i in angulos]
print(seno)

l5 = [mult.multiplicacao(i, i) for i in angulos]
print(l5)
