import tkinter as tk
from tkinter import filedialog, messagebox


# Caesar Cipher Function
def cipher(text, shift):

    result = ""

    for char in text:

        if char.isalpha():

            base = 65 if char.isupper() else 97

            result += chr((ord(char)-base+shift)%26+base)

        else:
            result += char

    return result


# Password Protection
def check_password():

    if pass_entry.get() == "1234":
        main_window()
    else:
        messagebox.showerror("Error","Wrong Password")


# Main Window
def main_window():

    login.destroy()

    global entry
    global shift_entry

    root = tk.Tk()

    root.title("Cyber Caesar Cipher")

    root.geometry("450x400")

    root.configure(bg="black")


    title = tk.Label(root,
    text="CYBER CAESAR CIPHER",
    fg="lime",
    bg="black",
    font=("Courier",16))

    title.pack(pady=10)


    entry = tk.Entry(root,
    width=30,
    bg="black",
    fg="lime",
    insertbackground="lime",
    font=("Courier",12))

    entry.pack(pady=10)


    shift_entry = tk.Entry(root,
    width=10,
    bg="black",
    fg="lime",
    insertbackground="lime",
    font=("Courier",12))

    shift_entry.pack(pady=10)


    tk.Button(root,
    text="Encrypt",
    command=encrypt).pack(pady=5)

    tk.Button(root,
    text="Decrypt",
    command=decrypt).pack(pady=5)


    root.mainloop()


# Encrypt Window
def encrypt():

    text = entry.get()
    shift = int(shift_entry.get())

    result = cipher(text,shift)

    result_window(result,"Encrypted Text")


# Decrypt Window
def decrypt():

    text = entry.get()
    shift = int(shift_entry.get())

    result = cipher(text,-shift)

    result_window(result,"Decrypted Text")


# Result Window
def result_window(text,title):

    win = tk.Toplevel()

    win.title(title)

    win.configure(bg="black")

    label = tk.Label(win,
    text=text,
    fg="lime",
    bg="black",
    font=("Courier",12))

    label.pack(pady=20)


    tk.Button(win,
    text="Copy",
    command=lambda: copy_text(text)).pack(pady=5)


    tk.Button(win,
    text="Save",
    command=lambda: save_file(text)).pack(pady=5)



# Copy Text
def copy_text(text):

    login.clipboard_clear()

    login.clipboard_append(text)



# Save File
def save_file(text):

    file = filedialog.asksaveasfilename(
    defaultextension=".txt")

    if file:

        f=open(file,"w")

        f.write(text)

        f.close()



# Login Window
login = tk.Tk()

login.title("Login")

login.geometry("300x200")


tk.Label(login,
text="Enter Password").pack(pady=10)


pass_entry = tk.Entry(login,show="*")

pass_entry.pack(pady=10)


tk.Button(login,
text="Login",
command=check_password).pack(pady=10)


login.mainloop()
