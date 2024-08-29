from tkinter import *

janela = Tk()

janela.geometry('640x480')
label = Label (janela, text= 'eduardo', font = ("arial bold",20),fg='black', bg= 'white' )
label.grid(column=10, row=10)

janela.mainloop()