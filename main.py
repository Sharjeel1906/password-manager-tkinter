from tkinter import *
from tkinter import messagebox
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password():
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range (nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_char = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_char+password_symbols+password_letters

    random.shuffle(password_list)

    password = "".join(password_list)

    pas_entry.insert(0,password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def press():
    web = web_entry.get()
    email = email_entry.get()
    password = pas_entry.get()

    new_data = {
        web:{
            "email" : email,
            "password" : password,
        }
    }
    if len(web) == 0 or len(password) == 0:
        messagebox.askokcancel(title="Oops", message="Please do not let any field empty")
    else:
        try:
            with open("data.json","r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json","w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            data.update(new_data)
            with open("data.json","w") as data_file:
                json.dump(data, data_file, indent=4)
        finally:
            web_entry.delete(0,END)
            pas_entry.delete(0,END)


def find_password():
    web = web_entry.get()
    try:
        with open("data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.askokcancel(title="Not Found", message="The file not found.")
    else:
        if web in data:
            email = data[web]["email"]
            password = data[web]["password"]
            messagebox.askokcancel(title = "INFO",message=f"Email={email}\n,Password = {password}")


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window .title("NEW PASSWORD GENERATOR")
window.config(padx=50,pady=50)


canvas = Canvas(width=200,height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=lock_img)
canvas.grid(row=0,column=1)

web_label = Label(text="Website:")
web_label.grid(row=1,column=0)

email_label = Label(text="Email/Username:")
email_label.grid(row=2,column=0)

password_label = Label(text="Password:")
password_label.grid(row=3,column=0)

web_entry = Entry(width=42)
web_entry.grid(row=1,column=1,columnspan = 2)
web_entry.focus()

email_entry = Entry(width=42)
email_entry.grid(row=2,column=1,columnspan=2)
email_entry.insert(0,"sharjeelahmed@gmail.com")

pas_entry = Entry(width=33)
pas_entry.grid(row =3,column=1)


gen_button = Button(text="Generate ",width=7,bg="white",highlightthickness=0,command=password)
gen_button.grid(row=3,column=2)

add_button = Button(text="Add",width=36,bg="white",highlightthickness=0,command=press)
add_button.grid(row=4,column=1,columnspan = 2)

search_button = Button(text="Search ",width=6,bg="white",highlightthickness=0,command=find_password)
search_button.grid(row=1,column=2)
window.mainloop()