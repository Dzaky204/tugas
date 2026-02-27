# Program menghitung volume tabung dan balok

import math

# ========================
# TABUNG
# ========================
jari_jari = float(input("Masukkan jari-jari tabung: "))
tinggi_tabung = float(input("Masukkan tinggi tabung: "))

volume_tabung = math.pi * jari_jari**2 * tinggi_tabung

print("\n=== TABUNG ===")
print("Volume:", volume_tabung)


# ========================
# BALOK
# ========================
panjang = float(input("\nMasukkan panjang balok: "))
lebar = float(input("Masukkan lebar balok: "))
tinggi_balok = float(input("Masukkan tinggi balok: "))

volume_balok = panjang * lebar * tinggi_balok

print("\n=== BALOK ===")
print("Volume:", volume_balok)