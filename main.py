from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("1520x1080")
window.resizable(False,False)

def show_register():
    def login():
        name = login_entry.get()
        password = password_entry.get()

        if name == "alex" and password == "aleeex":
            print("Hellooo")
            messagebox.showinfo("Success!","Hello!!!")
        else:
            messagebox.showinfo("Error!","Wrong login or password")

    name = Label(window,text= "registrator",fg = "red",font = ("Arial",25,"bold"))
    name.place(x=550,y=100)

    login_name = Label(window,text="login",fg = "green", font= ("Arial",10))
    login_name.place(x=300,y=200)

    login_entry = Entry(window,fg = "gray", bg = "white" ,highlightbackground= "red", highlightcolor="red",highlightthickness= 4, font= ("Arial", 20))
    login_entry.place(x =300,y=235)

    password_name = Label(window,text="password",fg = "green", font= ("Arial",10))
    password_name.place(x=300,y=310)


    password_entry = Entry(window,fg = "gray", bg = "white",highlightbackground= "red",highlightcolor= "red", highlightthickness= 4, font= ("Arial", 20), show= "*")
    password_entry.place(x =300,y=345)

    btn = Button(window,text="sign in", fg = "red",width= 16 ,font= ("Arial", 25), command= login)
    btn.place(x=750,y=430)





show_register()
mainloop()

