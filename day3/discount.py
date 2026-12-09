# calendar, dateutils
from datetime import date, datetime, timedelta

today = date.today()
print(today)  # 2026-12-09

time = datetime.now()
print(time)  # 2026-12-09 13:54:26.243404

print(type(today))  # <class 'datetime.date'>
print(type(time))  # <class 'datetime.datetime'>

print(today.day)  # 9
# Return day of the week, where Monday == 0 ... Sunday == 6
print(today.weekday())  # 2 Środa
# Return day of the week, where Monday == 1 ... Sunday == 7.
print(today.isoweekday())  # 3
print(today.year)  # 2026

# formatowanie dat
# %A: Pełna nazwa dnia tygodnia, np. "Monday", "Sunday".
print(today.strftime("%A"))  # Wednesday

# 09/12/2026
formated_date = datetime.now().strftime("%d/%m/%Y")
print(formated_date)  # 09/12/2026
print(formated_date.removeprefix("0"))  # 9/12/2026

object_date = datetime.strptime("9/12/2026", "%d/%m/%Y")
print(object_date)  # 2026-12-09 00:00:00
print(type(object_date))  # <class 'datetime.datetime'>

# tomorrow = today + 1 # TypeError: unsupported operand type(s) for +: 'datetime.date' and 'int'
#  days=0, seconds=0, microseconds=0,
#                 milliseconds=0, minutes=0, hours=0, weeks=0
tomorrow = today + timedelta(days=1)
print(tomorrow)  # 2026-12-10

products = [
    {"sku": 1, "exp_date": today, "price": 200},
    {"sku": 2, "exp_date": today, "price": 200},
    {"sku": 3, "exp_date": tomorrow, "price": 200},
    {"sku": 4, "exp_date": today, "price": 200},
    {"sku": 5, "exp_date": tomorrow, "price": 200},
    {"sku": 6, "exp_date": today, "price": 200},
]
