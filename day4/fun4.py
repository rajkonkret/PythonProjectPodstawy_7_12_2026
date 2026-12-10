# funkcja wew, funkcja zagnieżdżona
# używane w dekoratorach
from xml.sax.saxutils import XMLFilterBase


def fun1():
    print("To jest fun1")

    def fun2():
        print("To jest fun2")

    # fun2()
    # print(fun2)  # <function fun1.<locals>.fun2 at 0x000001F9966ABE20>
    return fun2  # zwraca adres funkcji (referencje)


xfun = fun1()  # To jest fun1, przypisanie adresu
print(xfun)  # <function fun1.<locals>.fun2 at 0x0000027526CCBE20>
print(type(xfun))  # <class 'function'>
xfun()  # To jest fun2
xfun()  # To jest fun2
xfun()
xfun()
xfun()
xfun()
xfun()
xfun()
