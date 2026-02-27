import tkinter as tk
from tkinter import messagebox
from datetime import datetime

BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        masuk = datetime.strptime(entry_masuk.get(), "%H:%M")
        keluar = datetime.strptime(entry_keluar.get(), "%H:%M")
        
        selisih = keluar - masuk
        jam = selisih.seconds // 3600
        
        biaya = jam * BIAYA_PER_JAM
        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, biaya)
    except:
        messagebox.showerror("Error", "Format waktu harus HH:MM")

root = tk.Tk()
root.title("Program Parkir")
root.geometry("400x400")

tk.Label(root, text="Aplikasi Parkir").pack(pady=10)

tk.Label(root, text="No Plat Polisi").pack()
entry_nopol = tk.Entry(root)
entry_nopol.pack()

tk.Label(root, text="Waktu Masuk (HH:MM)").pack()
entry_masuk = tk.Entry(root)
entry_masuk.pack()

tk.Label(root, text="Waktu Keluar (HH:MM)").pack()
entry_keluar = tk.Entry(root)
entry_keluar.pack()

tk.Label(root, text="Biaya").pack()
entry_biaya = tk.Entry(root)
entry_biaya.pack()

tk.Button(root, text="Hitung", command=hitung_biaya).pack(pady=10)

tk.Label(root, text="Biaya Per Jam Rp. 2.000", fg="red").pack(pady=10)

root.mainloop()