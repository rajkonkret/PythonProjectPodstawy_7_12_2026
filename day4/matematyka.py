import math

print(math.pi)  # 3.141592653589793
pi_radek = str(math.pi)
wynik = pi_radek.split(".")  # ['3', '141592653589793']
print(len(wynik[1]))  # długość 15

print(math.sqrt(25))  # 5.0

angle_radians = math.radians(30)
print(math.sin(angle_radians))  # 0.49999999999999994

angles = [0, 30, 45, 60, 90]

sin_values = [math.sin(math.radians(a)) for a in angles]

for s in sin_values:
    print(f"{angles[sin_values.index(s)]}: {s}")
# 0: 0.0
# 30: 0.49999999999999994
# 45: 0.7071067811865476
# 60: 0.8660254037844386
# 90: 1.0
