from tkinter import *
import tkinter as tk
root = Tk()
root.title("Calculatrice")
root.geometry("260x500")
root.resizable(0,0)
Calculatrice1 = []
Calculatrice = []

label_Calculatrice = Entry(root,justify="right",width=12,font=("Arial",30),bg="red")
def add(nam):
    Calculatrice1.append(nam)
    if nam == "x":
        Calculatrice.append("*")
    elif nam == "%":
        Calculatrice.append("/")
    else:
        Calculatrice.append(nam)
    label_Calculatrice.delete(0,tk.END)
    label_Calculatrice.insert(tk.END,"".join(Calculatrice1))
def play():
    def dailt():
         Calculatrice1.remove(Calculatrice1[len("".join(Calculatrice1))-1])
         Calculatrice.remove(Calculatrice[len("".join(Calculatrice))-1])
         label_Calculatrice.delete(0,tk.END)
         label_Calculatrice.insert(tk.END,"".join(Calculatrice1))
    def equals():
        if len("".join(Calculatrice)) >=3 :
            new_namber = eval("".join(Calculatrice))
            label_Calculatrice.delete(0,tk.END)
            label_Calculatrice.insert(tk.END,new_namber)
            Calculatrice.clear()
            Calculatrice1.clear()
    def End_delaty ():
        label_Calculatrice.delete(0,tk.END)
        Calculatrice.clear()
        Calculatrice1.clear()
        
    label_Calculatrice.place(x=-6,y=200)
    lb1 = Label(root)
    #len 4
    bt1 = Button(root, command=lambda : add("%"),text="%",width=5,height=2,font=(10))
    bt1.place(x=0,y=437)
    bt2 = Button(root, command=lambda : add("0"),text="0",width=5,height=2,font=(10))
    bt2.place(x=65,y=437)
    bt3 = Button(root, command=lambda : add("."),text=".",width=5,height=2,font=(10))
    bt3.place(x=130,y=437)
    bt4 = Button(root,command= equals,text="=",width=5,height=2,font=(10))
    bt4.place(x=195,y=437)
    #len 3
    bt5 = Button(root, command=lambda : add("7"),text="7",width=5,height=2,font=(10))
    bt5.place(x=0,y=375)
    bt6 = Button(root, command=lambda : add("8"),text="8",width=5,height=2,font=(10))
    bt6.place(x=65,y=375)
    bt7 = Button(root, command=lambda : add("9"),text="9",width=5,height=2,font=(10))
    bt7.place(x=130,y=375)
    bt8 = Button(root, command=lambda : add("+"),text="+",width=5,height=2,font=(10))
    bt8.place(x=195,y=375)
    #len 2
    bt9 = Button(root, command=lambda : add("4"),text="4",width=5,height=2,font=(10))
    bt9.place(x=0,y=313)
    bt10 = Button(root, command=lambda : add("5"),text="5",width=5,height=2,font=(10))
    bt10.place(x=65,y=313)
    bt11 = Button(root, command=lambda : add("6"),text="6",width=5,height=2,font=(10))
    bt11.place(x=130,y=313)
    bt12 = Button(root, command=lambda : add("-"),text="-",width=5,height=2,font=(10))
    bt12.place(x=195,y=313)
    #len 1
    bt13 = Button(root, command=lambda : add("1"),text="1",width=5,height=2,font=(10))
    bt13.place(x=0,y=251)
    bt14 = Button(root, command=lambda : add("2"),text="2",width=5,height=2,font=(10))
    bt14.place(x=65,y=251)
    bt15 = Button(root, command=lambda : add("3"),text="3",width=5,height=2,font=(10))
    bt15.place(x=130,y=251)
    bt16 = Button(root, command=lambda : add("x"),text="x",width=5,height=2,font=(10))
    bt16.place(x=195,y=251)
    # hai len 
    bt17 = Button(root, command= dailt  ,text="DEL",width=5,height=1,font=(10) )
    bt17.place(x=0,y=160)

    bt18 = Button(root, command=  End_delaty  ,text="AC",width=5,height=1,font=(10) )
    bt18.place(x=65,y=160)
play()
root.mainloop()