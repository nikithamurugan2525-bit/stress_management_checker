import Module1

Module1.news() # using the module

a = Module1.person['name']
print(a)

import platform
n = platform.system() # prints the system of the use
print(n)

from Module1 import person
print(person['age'])