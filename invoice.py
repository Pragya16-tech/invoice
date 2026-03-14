#invoice
from tkinter import*
win=Tk()

win.title("invoice project")
win.geometry("600x800")
win.config(bg="pink")
pq=IntVar()
pr=IntVar()
gst=IntVar()
tot=IntVar()
t=g=None
def bill():
    global g,t
    q=int(pq.get())
    r=int(pr.get())
    g=q*r*18//100
    t=q*r+g
    gst.set(g)
    tot.set(g)
def invoice():
    global g,t
    f=open("C:\\Users\\pragya\\OneDrive\\Desktop\\invoice.txt","w")
    f.write("GST   = ")
    f.write(str(g))
    f.write("\n")
    f.write("Total = ")
    f.write(str(t))
    

l1=Label(win,text="Welcome to Mishra pharmacy" ,font=("algerian" ,20,"bold"),fg="black",bg="pink")
l1.pack()

l2=Label(win,text="name",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l2.place(x=20,y=100)
e1=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5)
e1.place(x=120,y=100)

l3=Label(win,text="phone",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l3.place(x=20,y=160)
e2=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5)
e2.place(x=120,y=160)

l4=Label(win,text="NOP",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l4.place(x=20,y=220)
e3=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5)
e3.place(x=120,y=220)

l5=Label(win,text="QOP",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l5.place(x=20,y=280)
e4=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5,textvariable=pq)
e4.place(x=120,y=280)

l6=Label(win,text="POP",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l6.place(x=20,y=340)
e5=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5,textvariable=pr)
e5.place(x=120,y=340)

l7=Label(win,text="GST",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l7.place(x=20,y=400)
e6=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5,textvariable=gst)
e6.place(x=120,y=400)

l7=Label(win,text="DIS",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l7.place(x=20,y=460)
e6=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5)
e6.place(x=120,y=460)

l7=Label(win,text="TOTAL",font=("algerian" ,20,"bold"),fg="black",bg="pink")
l7.place(x=20,y=520)
e6=Entry(win,font=("algerian" ,20,"bold"),fg="black",bg="grey", bd=5,textvariable=tot)
e6.place(x=120,y=520)

b1=Button(win,text="Exit",font=("algerian" ,20,"bold"),bd=5,fg="white",bg="red",command=exit)
b1.place(x=50,y=610)
b2=Button(win,text="BILL",font=("algerian" ,20,"bold"),bd=5,fg="white",bg="red",command=bill)
b2.place(x=160,y=610)
b3=Button(win,text="INVOICE",font=("algerian" ,20,"bold"),bd=5,fg="white",bg="red",command=invoice)
b3.place(x=270,y=610)


win.mainloop()
