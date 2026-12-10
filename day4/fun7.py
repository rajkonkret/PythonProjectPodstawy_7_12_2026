# arg nazwane, keywords

def connect(**opcje):
    print(opcje)  # {}
    print(type(opcje))  # <class 'dict'>


connect()
connect(a=10)  # {'a': 10}
connect(a=10, b=99)  # {'a': 10, 'b': 99}
connect(a=10, name="Radek")  # {'a': 10, 'name': 'Radek'}


def all_args(*args, **kwargs):  # *values, **kwds
    print(args, kwargs)


all_args(1, 2, 3, 4, 5, name="Radek")  # (1, 2, 3, 4, 5) {'name': 'Radek'}
all_args(1, 2)  # (1, 2) {}
all_args(name="Radek")  # () {'name': 'Radek'}
