def all_params(a, b,/, c=42, d=345):
    print(f"{a=}, {b=}")
    print(f"{c=}, {d=}")


all_params(1, 2)
all_params(1, 2, 3)
all_params(1, 2, 3, 8)
# a=1, b=2
# c=3, d=8

all_params(1, 2, c=8)  # c=8, d=345

# TypeError: all_params() got some positional-only arguments passed as keyword arguments: 'a, b'
# / - oddziela argumenty pozycyjne od pozostałych
# all_params(a=1, b=5, c=9, d=89)
all_params(1, 5, c=9, d=89)
# a=1, b=5
# c=9, d=89
