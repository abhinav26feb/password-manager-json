from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json
import string

# ---------------------------- Search/Find Functionality ------------------------------- #
def search():
    website = website_entry.get().strip().lower()

    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No data file found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error",message=f"No details for {website} exists.")



# ---------------------------- PASSWORD GENERATOR ------------------------------- #

#Password Generator Project
def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = website_entry.get().strip().lower()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }
    if not website or not email or not password:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
    else:
        # write = json.dump() , Read = json.load() , Modify = json.update()
        try:
            with open("data.json", "r") as data_file:
                # Reading Data file
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            # Updating the old data with the new data
            data.update(new_data)

            with open("data.json", "w") as data_file:
                 # Saving updated data
                json.dump(data, data_file, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)

# ---------------------------- Search Suggestion ------------------------------- #
def update_suggestions(event):
    typed = website_entry.get().lower()

    suggestion_box.delete(0, END)

    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except:
        return

    for website in data.keys():
        if typed in website.lower():
            suggestion_box.insert(END, website)

# Click to autofill
def fill_entry(event):
    if suggestion_box.curselection():
        selected = suggestion_box.get(suggestion_box.curselection())
        website_entry.delete(0, END)
        website_entry.insert(0, selected)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

#Labels
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.grid(row=3, column=0)
password_label = Label(text="Password:")
password_label.grid(row=4, column=0)

#Entries
website_entry = Entry(width=30)
website_entry.grid(row=1, column=1)
website_entry.focus()
website_entry.bind("<KeyRelease>", update_suggestions)
suggestion_box = Listbox(height=5, width=30)
suggestion_box.grid(row=2, column=1)
suggestion_box.bind("<<ListboxSelect>>", fill_entry)
email_entry = Entry(width=30)
email_entry.grid(row=3, column=1)
email_entry.insert(0, "abhinavbhaskar@gmail.com")
password_entry = Entry(width=30)
password_entry.grid(row=4, column=1)

# Buttons
search_button = Button(text="Search",command=search,width=15)
search_button.grid(row=1, column=2)
generate_password_button = Button(text="Generate Password", command=generate_password,width=15)
generate_password_button.grid(row=4, column=2)
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=5, column=1, columnspan=2)

window.mainloop()