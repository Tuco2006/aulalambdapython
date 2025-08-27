import math

celsius = [10, 20, 30]
convert = lambda i: i * 9/5 + 32
a = [convert(i) for i in celsius]
print(a)