# 🔐 Secret Notes (Python Tkinter Encryption App)

A desktop note-taking and encryption application built with Python's built-in `tkinter` and `base64` libraries. Users can write confidential notes,
encrypt them using a custom Master Key, save them locally, and decrypt them back into readable text whenever needed. Developed as a practical GUI and 
cryptography project during the 100 Days of Python bootcamp.

## ✨ Features

* **Vigenère + Base64 Encryption:** Secures sensitive notes using a user-defined Master Key before saving them to a local text file (`mysecret.txt`).
* **Smart Decryption & Retry Support:** Decodes encrypted strings back to plain text when the correct Master Key is entered,
* and preserves the original ciphertext in memory if a wrong key is tried first.
* **Persistent File Storage:** Appends titled encrypted entries cleanly to `mysecret.txt` without overwriting previous notes.
* **Input Validation & Alerts:** Displays `messagebox` warnings if required fields (Title, Secret Note, or Master Key) are left empty or if invalid text is submitted for decryption.
* **Custom Secret-Themed GUI:** Styled with a dark-mode interface, custom header icon (`Pillow`), and automatic field clearing after encryption.

## 🛠️ Built With

* **Python 3**
* `tkinter` (GUI widgets, layout management, and `messagebox` alerts)
* `base64` (URL-safe Base64 encoding and decoding combined with key-based character shifting)
* `Pillow` (`PIL` image processing and resizing for the application logo)

## 🚀 How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/BaranBasar/Secret-Notes-Encrypt
   ```

2. Install the required dependency (`Pillow`):
   ```bash
   pip install pillow
   ```

3. Navigate to the project folder and run `main.py`:
   ```bash
   python main.py
   ```

4. **To Encrypt:** Enter a title, your secret note, and a Master Key, then click **Save & Encrypt**.
5. **To Decrypt:** Paste the encrypted string into the secret text box, enter your Master Key, and click **Decrypt**.

## 📝 Acknowledgments & Development Notes

* Inspired by the Secret Notes GUI project in Atıl Samancıoğlu's Python Bootcamp.
* Cipher logic (`encode`/`decode` with `base64` and character shifting) was researched via StackOverflow and Python documentation,
*  then enhanced with in-memory ciphertext caching so users can re-enter the Master Key seamlessly after a typo.
