# import base64
# data = "aHR0cHM6Ly90bnM0bHBnbXppaXlwbnh4emVsNXNzNW55dTBuZnRvbC5sYW1iZGEtdXJsLnVzLWVhc3QtMS5vbi5hd3MvcmFtcC1jaGFsbGVuZ2UtaW5zdHJ1Y3Rpb25zLw=="
# decoded = base64.b64decode(data).decode("utf-8")
# print(decoded)

import tkinter as tk
from tkinter import messagebox
import base64

def encode_base64():
    data = text_input.get("1.0", tk.END).strip()
    if not data:
        messagebox.showwarning("Warning", "Please enter some text to encode.")
        return
    try:
        encoded = base64.b64encode(data.encode("utf-8")).decode("utf-8")
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, encoded)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def decode_base64():
    data = text_input.get("1.0", tk.END).strip()
    if not data:
        messagebox.showwarning("Warning", "Please enter some Base64 text to decode.")
        return
    try:
        decoded = base64.b64decode(data).decode("utf-8")
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, decoded)
    except Exception as e:
        messagebox.showerror("Error", f"Invalid Base64 string:\n{e}")

# GUI Setup
root = tk.Tk()
root.title("Base64 Encoder / Decoder")
root.geometry("600x500")
root.resizable(False, False)
root.config(bg="#f4f6f8")

# Title
tk.Label(root, text="🔐 Base64 Encoder / Decoder", font=("Arial", 16, "bold"), bg="#f4f6f8").pack(pady=10)

# Input box
tk.Label(root, text="Input:", font=("Arial", 12), bg="#f4f6f8").pack(anchor="w", padx=20)
text_input = tk.Text(root, height=8, width=70, font=("Consolas", 10))
text_input.pack(padx=20, pady=5)

# Buttons
button_frame = tk.Frame(root, bg="#f4f6f8")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Encode →", command=encode_base64, bg="#0078D7", fg="white", font=("Arial", 12), width=12).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="← Decode", command=decode_base64, bg="#28a745", fg="white", font=("Arial", 12), width=12).grid(row=0, column=1, padx=10)

# Output box
tk.Label(root, text="Output:", font=("Arial", 12), bg="#f4f6f8").pack(anchor="w", padx=20)
text_output = tk.Text(root, height=8, width=70, font=("Consolas", 10), bg="#f0f0f0")
text_output.pack(padx=20, pady=5)

# Footer
tk.Label(root, text="Made with ❤️ in Python", font=("Arial", 9), bg="#f4f6f8", fg="#777").pack(side="bottom", pady=5)

root.mainloop()
