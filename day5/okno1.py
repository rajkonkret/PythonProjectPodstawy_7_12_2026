import tkinter
from unittest import main


class MyGui:
    """
    Okienko
    """

    def hello(self):
        # print("Hello Python")
        self.label1.config(text="Hello Python")

    def __init__(self):
        self.main_window = tkinter.Tk()
        self.main_window.title("Kurs Python")
        self.main_window.geometry("640x480")

        self.button = tkinter.Button(self.main_window, text="Kliknij mnie", command=self.hello)
        self.label1 = tkinter.Label(self.main_window, text="Wynik")

        self.button.pack()
        self.label1.pack(pady=10)

        tkinter.mainloop()


my_gui = MyGui()
