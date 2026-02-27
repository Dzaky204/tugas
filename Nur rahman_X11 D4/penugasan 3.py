import tkinter as tk
from tkinter import messagebox

# ================== Fungsi ==================
def simpan_data():
    messagebox.showinfo(
        "Data Siswa",
        f"Nama Lengkap : {entry_nama.get()}\n"
        f"Tanggal Lahir : {entry_tgl.get()}\n"
        f"Asal Sekolah : {entry_sekolah.get()}\n"
        f"NISN : {entry_nisn.get()}\n"
        f"Nama Ayah : {entry_ayah.get()}\n"
        f"Nama Ibu : {entry_ibu.get()}\n"
        f"No HP : {entry_telp.get()}\n"
        f"Alamat : {text_alamat.get('1.0', tk.END)}"
    )

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_tgl.delete(0, tk.END)
    entry_sekolah.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_telp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# ================== Window ==================
root = tk.Tk()
root.title("Program Data Siswa")
root.geometry("500x600")
root.configure(bg="#eaeaea")

# ================== Judul ==================
judul = tk.Label(
    root,
    text="DATA SISWA BARU",
    font=("Arial", 16, "bold"),
    bg="#7ee6ea",
    pady=10
)
judul.pack(fill=tk.X)

# ================== Frame ==================
frame = tk.Frame(root, bg="#eaeaea", padx=20, pady=10)
frame.pack()

def buat_input(text, row):
    tk.Label(frame, text=text, bg="#eaeaea").grid(row=row, column=0, sticky="w", pady=5)
    entry = tk.Entry(frame, width=40)
    entry.grid(row=row, column=1, pady=5)
    return entry

entry_nama = buat_input("Nama Lengkap", 0)
entry_tgl = buat_input("Tanggal Lahir", 1)
entry_sekolah = buat_input("Asal Sekolah", 2)
entry_nisn = buat_input("NISN", 3)
entry_ayah = buat_input("Nama Ayah", 4)
entry_ibu = buat_input("Nama Ibu", 5)
entry_telp = buat_input("Nomor Telepon / HP", 6)

# ================== Alamat ==================
tk.Label(frame, text="Alamat", bg="#eaeaea").grid(row=7, column=0, sticky="nw", pady=5)
text_alamat = tk.Text(frame, width=30, height=4)
text_alamat.grid(row=7, column=1)

# ================== Tombol ==================
frame_btn = tk.Frame(root, bg="#7ee6ea", pady=10)
frame_btn.pack(fill=tk.X)

tk.Button(frame_btn, text="Hapus", bg="#e67c73", fg="white", width=10, command=hapus_data).pack(side=tk.RIGHT, padx=10)
tk.Button(frame_btn, text="Simpan", bg="#e67c73", fg="white", width=10, command=simpan_data).pack(side=tk.RIGHT)

root.mainloop()