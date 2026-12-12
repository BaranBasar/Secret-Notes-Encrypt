import tkinter as tk
from tkinter import messagebox
import base64
from PIL import Image, ImageTk

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_and_encrypt():

    title = entry_title.get()
    secret = text_secret.get("1.0", tk.END).strip()
    master_key = entry_master.get()
    key = entry_master.get()

    if len(title) == 0 or len(secret) == 0 or len(master_key) == 0:
        messagebox.showwarning("Error!", "Please enter all info.!!!")
    else:
        encrypted_message = encode(key, secret)

    with open("mysecret.txt", "a", encoding="utf-8") as data_file:
        data_file.write(f"{title}\n{encrypted_message}\n")

    entry_title.delete(0, tk.END)
    entry_master.delete(0, tk.END)
    text_secret.delete("1.0", tk.END)

saved_encrypted_text = ""

def decrypt_notes():
    global saved_encrypted_text
    current_text = text_secret.get("1.0", tk.END).strip()
    master_key = entry_master.get()

    if len(current_text) == 0 or len(master_key) == 0:
        messagebox.showwarning("Error!", "Please enter all info.!!!")
        return


    try:
        decrypted_message = decode(master_key, current_text)
        saved_encrypted_text = current_text
        text_secret.delete("1.0", tk.END)
        text_secret.insert(tk.END, decrypted_message)
    except Exception:

        if saved_encrypted_text != "":
            try:
                decrypted_message = decode(master_key, saved_encrypted_text)
                text_secret.delete("1.0", tk.END)
                text_secret.insert(tk.END, decrypted_message)
            except Exception:
                messagebox.showwarning(title="Error!", message="Please enter encrypted text!")
        else:
            messagebox.showwarning(title="Error!", message="Please enter encrypted text!")

window = tk.Tk()
window.title("Secret Notes")
window.geometry("450x650")
window.configure(background="Black")
window.resizable(width=False, height=False)

logo_img = Image.open("image.png")
logo_img = logo_img.resize((100, 100))
Logo_photo = ImageTk.PhotoImage(logo_img)

label_logo = tk.Label(window, image=Logo_photo, bg="white")
label_logo.pack(pady=5)

label_title = tk.Label(window, text="Secret Notes Titles", bg="Red", font=("Arial", 15))
label_title.pack(pady=2)
entry_title = tk.Entry(window, width=15, font=("Arial", 25))
entry_title.pack()

label_secret = tk.Label(window, text="Enter Secret Notes", bg="Red", fg="black")
label_secret.pack(pady=5)
text_secret = tk.Text(window, width=30, height=12)
text_secret.pack()

label_master = tk.Label(window, text="Enter Master Key", bg="Red", fg="black")
label_master.pack(pady=5)
entry_master = tk.Entry(window, width=30)
entry_master.pack()

save_button = tk.Button(window, text="Save & Encrypt", bg="Gold", fg="black", command=save_and_encrypt)
save_button.pack(pady=10)

decrpyt_button = tk.Button(window, text="Decrypt", bg="Gold", fg="black", command=decrypt_notes)
decrpyt_button.pack(pady=5)

window.mainloop()

