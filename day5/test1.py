from first import calculator1, calculator1 as c
from first.calculator1 import div      # importing the specific function from that modules

print(calculator1.add(12, 34))
print(c.mul(10,32))
print(div(20,2))

from first.mymodule import hi as h
print(h())