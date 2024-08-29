from tkinter import *

janela = Tk()

janela.geometry('640x480')
label = Label (janela, text= "Eduardo", font = ("Arial Bold", 20),fg='green', bg='black')
label.grid(column=10, row = 20)

janela.mainloop()

