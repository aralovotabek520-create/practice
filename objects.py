''' OBJECTS
(1) What is object 
(2) Iterablr objects & RANGE 
(3) DICTIONARY 
(4) Error handling system
'''

import array  # package/moduls
import math  # package
from math import ceil, asin
print("======  What is object =====")
# An object has state and method properties.
# Everything is object in Python!

print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))


# P aradigm > Functional Pogramming & OOP
# OOP 4 CONCEPTS > Abstruction |  Encapsulation | Inheritance | Polimorphism
result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)
