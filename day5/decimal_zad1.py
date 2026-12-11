# decimal - ominiecie problemu zaokrągleń

from decimal import Decimal

kwota1 = Decimal('10.25')
kwota2 = Decimal('5.25')

print(kwota1)
print(kwota2)
# 10.25
# 5.25

print(kwota1 + kwota2)  # 15.50

precyzja = Decimal('0.00')

podatek = Decimal('0.23')
kwota_z_podatkiem = kwota1 * (1 + podatek)
print("Kwota z podatkiem:", kwota_z_podatkiem)
print("Kwota z podatkiem:", kwota_z_podatkiem.quantize(precyzja))
# 10.25
# 5.25
# 15.50
# Kwota z podatkiem: 12.6075
# Kwota z podatkiem: 12.61
