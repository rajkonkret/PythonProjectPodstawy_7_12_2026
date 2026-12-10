# import fun1
#
# print(50 * "-")
# fun1.dodaj2(6, 90)
# --------------------------------------------------
# 96

import pakiet

print(50 * "-")
# pakiet.powitanie()  # AttributeError: module 'pakiet' has no attribute 'powitanie'

from pakiet import fun

fun.powitanie()  # Jestem pakietem

import pakiet.fun as pk  # jako alias

pk.powitanie()

# po dodaniu __all__ w __init__.py
pakiet.info()
# Numer pakietu: 2.134.56.78
