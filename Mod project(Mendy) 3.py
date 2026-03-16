from tkinter import messagebox
from tkinter import *
from tkinter.ttk import Progressbar
import time

root = Tk()
root.title("Expense Checker")

original = PhotoImage(file="freepik__convert-this-image-to-png-form-of-an-image-and-mak__58244.png")

root.geometry(f"{original.width()}x{original.height()}")

image_label = Label(root,image=original)
image_label.pack(fill="both",expand=True)

main_frame = Frame(image_label,bg="",bd=0)
main_frame.place(relx=0.5,rely=0.5,anchor="center")

label = Label(
    main_frame,
    text="Welcome to your expense checker portfolio\nPlease wait as the program loads\nLoading...",
    font=("sans-serif",20),
    fg="green",
    background="black"
)
label.pack(pady=10)

Load_Bar = Progressbar(main_frame,orient=HORIZONTAL,length=300,mode="determinate")
Load_Bar.pack(pady=10)

percent_label = Label(main_frame,text="0%",font=("Arial",16),bg="white")
percent_label.pack(pady=10)

def start_loading():

    if Load_Bar["value"] < 100:
        Load_Bar["value"] += 1
        percent_label.config(text=f"{int(Load_Bar['value'])}%")
        root.after(50,start_loading)
    else:
        root.destroy()
        open_login()

def resizewindow(event):
    new_photo = original.subsample(1,1)
    image_label.config(image=new_photo)
    image_label.image = new_photo

root.bind("<Configure>",resizewindow)

def open_login():

    welcome_window = Tk()
    welcome_window.title("Welcome!!!")
    welcome_window.geometry("400x200")

    frame = Frame(welcome_window)
    frame.place(relx=0.5,rely=0.5,anchor="center")

    user_name = Label(frame,text="USERNAME:",width=20,bg="black",fg="White")
    user_name.grid(row=0,column=0,pady=5)

    usernameentry = Entry(frame,bg="black",fg="white")
    usernameentry.grid(row=0,column=1)

    Password = Label(frame,text="Password:",width=20,bg="black",fg="white")
    Password.grid(row=1,column=0,pady=5)

    Passwordentry = Entry(frame,show="*",justify="center",bg="black",fg="white")
    Passwordentry.grid(row=1,column=1)

    def on_click():
        welcome_window.destroy()
        open_window()

    LoginButtton = Button(frame,text="Log in",command=on_click)
    LoginButtton.grid(row=2,column=0,columnspan=2,pady=10)

    welcome_window.mainloop()

def open_window():

    from tkinter import filedialog

    def Openfile():
        filedialog.askopenfile()

    def Savefile():
        filedialog.asksaveasfile(filetypes=[("Text file",".txt"),
                                            ("HTML file",".html"),
                                            ("All files","*.*")])

    def Exitfile():
        new_window.destroy()

    new_window = Tk()
    new_window.title("Expense checker")

    image = PhotoImage(file="freepik__convert-this-image-to-png-form-of-an-image-and-mak__58246.png")

    new_window.geometry(f"{image.width()}x{image.height()}")

    expenses = {
        "airtime":[],
        "food":[],
        "transport":[]
    }

    image_label2 = Label(new_window,image=image)
    image_label2.pack(fill="both",expand=True)

    main_frame2 = Frame(image_label2,bg="")
    main_frame2.place(relx=0.5,rely=0.5,anchor="center")

    menubar = Menu(new_window)
    new_window.config(menu=menubar)

    Filemenu = Menu(menubar,tearoff=0)
    menubar.add_cascade(label="File",menu=Filemenu)

    Filemenu.add_command(label="Open",command=Openfile)
    Filemenu.add_command(label="Save",command=Savefile)
    Filemenu.add_separator()
    Filemenu.add_command(label="Exit",command=Exitfile)

    Text_Label = Label(main_frame2,
                       text="Type 'done' as category when finished",
                       font=("sans-serif",20))

    Text_label3 = Label(main_frame2,
                        text="Choose a category from the list below",
                        font=("sans-serif",20))

    Text_Label.pack()
    Text_label3.pack()

    listbox = Listbox(main_frame2,height=5,width=20,borderwidth=5)
    listbox.config(font=("sans-serif",12))

    listbox.insert(END,"airtime")
    listbox.insert(END,"food")
    listbox.insert(END,"transport")
    listbox.insert(END,"done")

    def toggle_listbox():
        if listbox.winfo_viewable():
            listbox.pack_forget()
            toggle_btn.config(text="Show Categories")
        else:
            listbox.pack()
            toggle_btn.config(text="Hide Categories")

    toggle_btn = Button(main_frame2,text="Show Categories",command=toggle_listbox)
    toggle_btn.pack()

    Input = Label(main_frame2,text="Input category here",font=("sans-serif",16))
    New_Category = Entry(main_frame2,width=15)
    New_Category.config(font=("ink free",12),bg="white",fg="green")

    Input2 = Label(main_frame2,text="Input amount here",font=("sans-serif",16))
    Category_amount = Entry(main_frame2,width=15)
    Category_amount.config(font=("sans-serif",12),bg="white",fg="green")

    Input.pack()
    New_Category.pack()
    Input2.pack()
    Category_amount.pack()

    summary_label = Label(main_frame2,text="",justify=LEFT,font=("sans-serif",14))
    summary_label.pack()

    def show_summary():

        summary="\nExpense Summary:\n"

        for category,amounts in expenses.items():
            total=sum(amounts)
            summary += f"{category}: {amounts} | Total: {total}\n"

            if amounts:
                summary += f"Max {category}: {max(amounts)}\n"

        if any(expenses.values()):
            max_category=max(expenses,key=lambda c: sum(expenses[c]))
            summary += f"\nHighest expense category: {max_category}, amount: {sum(expenses[max_category])}"

        summary_label.config(text=summary)

    def confi_rm():

        category=New_Category.get().lower()
        amt=Category_amount.get()

        if category=="done":
            show_summary()
            return

        if category=="" or amt=="":
            summary_label.config(text="Please enter a category and amount!!!")
            return

        while category not in expenses:

            input3=messagebox.askyesno("Alert!!!",
                                       "Expense not in listbox would you like to add it?")

            if input3:
                expenses[category]=[]
                listbox.insert(END,category)
                break
            else:
                return

        try:

            amount=int(Category_amount.get())

            if amount<=0:
                summary_label.config(text="Enter a positive number!")
                return

            expenses[category].append(amount)

            answer=messagebox.askyesno("Continue",
                                       "Do you want to add another expense?")

            if answer:

                summary_label.config(text=f"{amount} added to {category}. Enter another expense.")
                New_Category.delete(0,END)
                Category_amount.delete(0,END)

            else:
                show_summary()

        except ValueError:
            summary_label.config(text="Invalid amount. Enter a number.")

    confirm_Button = Button(main_frame2,text="Confirm",command=confi_rm)
    confirm_Button.pack(pady=10)

    new_window.mainloop()

root.after(500,start_loading)

root.mainloop()