def all_params(a, b, /, c=42, d=345):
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

print(50 * "-")


def all_params_full(name, b, /, c=42, *args, d=67, **kwargs):
    print(f"{name=}, {b=}")
    print(f"{c=}, {d=}")
    print(f"{args=}, {kwargs=}")


all_params_full("radek", 1)  # name='radek', b=1
all_params_full("radek", 1, c=56)  # c=56, d=67
all_params_full("radek", 1, 56)  # c=56, d=67
all_params_full("radek", 1, 56, 6, 9, 1, 2, 3, 4, 5, 6, 7)  # args=(6, 9, 1, 2, 3, 4, 5, 6, 7), kwargs={}
all_params_full("radek", 1, 56, 6, 9, 1, 2, 3, 4, 5, 6, 7, d=100)  # c=56, d=100
all_params_full("radek", 1, 56, 6, 9, 1, 2, 3, 4, 5, 6, 7, d=100, a=10, b=100)
# args=(6, 9, 1, 2, 3, 4, 5, 6, 7), kwargs={'a': 10, 'b': 100}
all_params_full("radek", 1, 56, 6, 9, 1, 2, 3, 4, 5, 6, 7, d=100, a=10, b=100, name="Tomek")
# args=(6, 9, 1, 2, 3, 4, 5, 6, 7), kwargs={'a': 10, 'b': 100, 'name': 'Tomek'}
